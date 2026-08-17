class BestMatchFinder:

    def find(self, similarity_matrix):

        results = []

        for reference in similarity_matrix:

            best = max(
                reference["matches"],
                key=lambda x: x["similarity"]
            )

            results.append({

                "reference_line": reference["reference_line"],

                "best_assignment_line": best["assignment_line"],

                "similarity": best["similarity"]

            })

        return results