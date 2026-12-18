"""Compile each project in an installed SDK, run seat policies and verify replay."""
import asyncio
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import re

from megumi import history_fingerprint
from megumi.worldkit import compile_world, policies_for, streams_for

ROOT = Path(__file__).resolve().parent


async def verify():
    entries = json.loads((ROOT / "catalog.json").read_bytes())
    ids = [entry["id"] for entry in entries]
    assert ids and len(ids) == len(set(ids))
    assert {p.name for p in (ROOT / "worlds").iterdir()} == {i + ".json" for i in ids}
    for entry in entries:
        name = entry["id"]
        assert re.fullmatch("[a-z0-9]{1,32}", name)
        path = ROOT / "worlds" / (name + ".json")
        assert not path.is_symlink()
        data = path.read_bytes()
        assert sha256(data).hexdigest() == entry["sha256"]
        doc = json.loads(data)
        assert doc["type"] == "project" and doc["runtime"] == version("megumi-engine")
        source = doc["world"]
        assert source["title"] == entry["title"]
        world, names, menu, signals = compile_world(source)
        for seed in (0, 1):
            policies = policies_for(source, names, menu, signals)
            session = world.session(17, seats=policies, streams=streams_for(source, seed))
            async for event in session.stream(auto=True):
                assert event["event"] != "waiting"
            assert session.line.t == source["rounds"]
            bundle = world.export(session)
            digest = history_fingerprint(world.replay(bundle.to_json()))
            assert digest == bundle.to_dict()["fingerprint"]
            print(name, seed, len(names), session.line.t, digest)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("verification requires Python assertions")
    asyncio.run(verify())
