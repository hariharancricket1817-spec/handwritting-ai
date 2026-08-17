class TraditionalComparator:

    def compare(self, reference, assignment):

        similarities = {}

        for key in reference.keys():

            r = reference[key]
            a = assignment[key]

            maximum = max(r, a)

            if maximum == 0:
                similarities[key] = 1.0
            else:
                similarities[key] = 1 - abs(r - a) / maximum

        overall = sum(similarities.values()) / len(similarities)

        return overall, similarities