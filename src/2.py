import datetime
import random


def getBirthdays(numberOfBirthdays):
    birthdays = []
    for i in range(numberOfBirthdays):
        # The year is unimportant for our simulation;
        # all birthdays are in the same year.
        startOfYear = datetime.date(2001, 1, 1)

        # Get a random day in the year.
        randomNumberOfDays = datetime.timedelta(random.randint(0, 364))
        birthday = startOfYear + randomNumberOfDays
        birthdays.append(birthday)

    return birthdays


def getMatch(birthdays):
    """Returns the date object of a birthday that occurs more than once
    in the birthdays list."""
    if len(birthdays) == len(set(birthdays)):
        return None  # All birthdays are unique.

    # Compare each birthday to every other birthday.
    for a, birthdayA in enumerate(birthdays):
        for birthdayB in birthdays[a + 1:]:
            if birthdayA == birthdayB:
                return birthdayA


MONTHS = (
    'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
)

while True:
    print('How many birthdays shall I generate? (Max 100)')
    response = input('> ')

    if response.isdecimal() and (0 < int(response) <= 100):
        numBDays = int(response)
        break

print('Here are', numBDays, 'birthdays:')

birthdays = getBirthdays(numBDays)

for i, birthday in enumerate(birthdays):
    if i != 0:
        print(',', end='')

    monthName = MONTHS[birthday.month - 1]
    dateText = '{} {}'.format(monthName, birthday.day)
    print(dateText, end='')

print()
print()

match = getMatch(birthdays)

if match is not None:
    monthName = MONTHS[match.month - 1]
    dateText = '{} {}'.format(monthName, match.day)
    print('Multiple people have a birthday on', dateText)
else:
    print('There are no matching birthdays.')

print()
print('Generating', numBDays, 'random birthdays 100,000 times...')
input('Press Enter to begin...')

simMatch = 0  # How many simulations had matching birthdays.

for i in range(100_000):
    # Report progress every 10,000 simulations.
    if i % 10_000 == 0:
        print(i, 'simulations run...')

    birthdays = getBirthdays(numBDays)

    if getMatch(birthdays) is not None:
        simMatch += 1

print('100,000 simulations run.')

# Display simulation results.
probability = round(simMatch / 100_000 * 100, 2)

print('Out of 100,000 simulations of', numBDays, 'people, there was a')
print('matching birthday in that group', simMatch, 'times. This means')
print('that', numBDays, 'people have a', probability, '% chance of')
print('having a matching birthday in their group.')
print("That's probably more than you would think!")