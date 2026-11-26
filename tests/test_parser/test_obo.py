import io
import textwrap
import unittest

import pronto


class TestOboParser(unittest.TestCase):
    def test_typedef_union_of(self):
        doc = textwrap.dedent(
            """
            format-version: 1.4

            [Typedef]
            id: rel1

            [Typedef]
            id: rel2

            [Typedef]
            id: rel3
            union_of: rel1
            union_of: rel2
            """
        ).encode("utf-8")
        ont = pronto.Ontology(io.BytesIO(doc))
        rel3 = ont.get_relationship("rel3")
        self.assertEqual(
            rel3.union_of,
            pronto.RelationshipSet(
                {ont.get_relationship("rel1"), ont.get_relationship("rel2")}
            ),
        )
