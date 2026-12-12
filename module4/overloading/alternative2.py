#variable positional arguments

"""Create a Statistics class with an average(*numbers) method.

It should:
- Accept any number of numbers.
- Return their arithmetic mean.
- Handle the case where no numbers are supplied without causing a division-by-zero error."""

class Statistics:
    @staticmethod
    def average(*args):
        if len(args) == 0:
            return 0
        return sum(args)/len(args)