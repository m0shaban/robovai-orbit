import pytest
from robovai_orbit import ContentOrbit, PostPayload

def test_payload_dataclass():
    payload = PostPayload(title="Hello World", content="Test body", tags=["ai", "python"])
    assert payload.title == "Hello World"
    assert len(payload.tags) == 2

def test_orbit_publish():
    orbit = ContentOrbit()
    payload = PostPayload(title="Test", content="Body")
    res = orbit.publish(payload, channels=["custom_channel"])
    assert "custom_channel" in res
