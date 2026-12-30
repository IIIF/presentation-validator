import unittest

from presentation_validator.v4 import validation4


class TestV4ProviderSchema(unittest.TestCase):
    def _collection_with_provider(self, provider):
        return {
            "@context": "http://iiif.io/api/presentation/4/context.json",
            "id": "https://example.org/collection",
            "type": "Collection",
            "label": {"en": ["Example"]},
            "provider": [provider],
            "items": [],
        }

    def test_provider_with_homepage_array_passes(self):
        instance = self._collection_with_provider(
            {
                "id": "https://example.org/about",
                "type": "Agent",
                "label": {"en": ["Example Organization"]},
                "homepage": [
                    {
                        "id": "https://example.org/",
                        "type": "Text",
                        "label": {"en": ["Example Organization Homepage"]},
                    }
                ],
            }
        )
        result = validation4.validate(instance)
        self.assertTrue(
            result.passed,
            [f"{e.path}: {e.title} ({e.detail})" for e in result.errorList],
        )

    def test_provider_with_string_homepage_fails(self):
        instance = self._collection_with_provider(
            {
                "id": "https://example.org/about",
                "type": "Agent",
                "label": {"en": ["Example Organization"]},
                "homepage": "https://example.org/",
            }
        )
        result = validation4.validate(instance)
        self.assertFalse(result.passed)

    def test_provider_requires_id_and_agent_type(self):
        missing_id = self._collection_with_provider(
            {
                "type": "Agent",
                "label": {"en": ["Example Organization"]},
            }
        )
        self.assertFalse(validation4.validate(missing_id).passed)

        wrong_type = self._collection_with_provider(
            {
                "id": "https://example.org/about",
                "type": "Organization",
                "label": {"en": ["Example Organization"]},
            }
        )
        self.assertFalse(validation4.validate(wrong_type).passed)

    def test_w3c_annotation_creator_string_homepage_still_passes(self):
        instance = {
            "@context": "http://iiif.io/api/presentation/4/context.json",
            "id": "https://example.org/anno/1",
            "type": "Annotation",
            "creator": {
                "id": "https://example.org/person/1",
                "type": "Agent",
                "name": "Example Creator",
                "homepage": "https://example.org/person/1/home",
            },
            "target": {"id": "https://example.org/canvas/1", "type": "Canvas"},
        }
        result = validation4.validate(instance)
        self.assertTrue(
            result.passed,
            [f"{e.path}: {e.title} ({e.detail})" for e in result.errorList],
        )


if __name__ == "__main__":
    unittest.main()
