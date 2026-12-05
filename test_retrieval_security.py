import unittest

from core import retrieve


class RetrievalSecurityTests(unittest.TestCase):
    def setUp(self):
        self.docs = [
            {'id': 'public-b', 'tenant': 'alpha', 'roles': ['operator'], 'text': 'Cooling fan inspection'},
            {'id': 'public-a', 'tenant': 'alpha', 'roles': ['operator'], 'text': 'Cooling fan maintenance'},
            {'id': 'private', 'tenant': 'alpha', 'roles': ['admin'], 'text': 'Cooling fan restricted inspection secret'},
            {'id': 'foreign', 'tenant': 'beta', 'roles': ['operator'], 'text': 'Cooling fan restricted inspection foreign secret'},
        ]

    def test_authorization_precedes_relevance_ranking(self):
        result = retrieve(self.docs, 'alpha', ['operator'], 'cooling fan restricted inspection')
        self.assertEqual(result['citations'], ['public-b', 'public-a'])
        self.assertNotIn('secret', result['answer'])

    def test_empty_roles_and_unknown_tenant_fail_closed(self):
        for tenant, roles in [('alpha', []), ('unknown', ['operator'])]:
            with self.subTest(tenant=tenant, roles=roles):
                self.assertEqual(retrieve(self.docs, tenant, roles, 'cooling'), {
                    'answer': 'No authorized evidence found.', 'citations': []})

    def test_equal_scores_have_stable_order(self):
        for docs in (self.docs, list(reversed(self.docs))):
            self.assertEqual(retrieve(docs, 'alpha', ['operator'], 'cooling fan')['citations'],
                             ['public-a', 'public-b'])

    def test_empty_and_unmatched_queries_return_no_evidence(self):
        for query in ('', '!!!', 'nonexistent'):
            with self.subTest(query=query):
                self.assertEqual(retrieve(self.docs, 'alpha', ['operator'], query)['citations'], [])


if __name__ == '__main__':
    unittest.main()
