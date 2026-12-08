# Fernhill Cafés

Fernhill Cafés is invented for this course. So are its cafés, its people and its numbers.

Fernhill runs five cafés in one town. After every visit a customer can answer a one-question survey on a card or a QR code:

> How likely is it that you would recommend Fernhill to a friend or colleague? (0 to 10)

There is an optional comment box. About half of people leave it empty.

Every Monday the survey tool exports last week's answers as a CSV file. Your team, the data team, runs `pulse` on that file and sends the report to Noor and the café managers.

## Who is who

| Person | Role | What they want from the report |
| --- | --- | --- |
| Noor | Head of operations | One number per café she can trust, every Monday, to decide where to spend her week |
| Kofi | Manager, Harbour St (the oldest café) | To know whether his regulars are happy |
| Ama | Manager, Mill Lane | To know what to fix first |
| The board | Owners, meet monthly | A short summary they can compare month to month |

You and your coding agent are the data team. The agent writes code and opens pull requests. You decide what gets built, review what comes back, and merge it.

## The cafés

| Café | Opened | Responses in week 48 |
| --- | --- | --- |
| Harbour St | 2014 | 96 |
| Mill Lane | 2015 | 88 |
| Old Market | 2018 | 41 |
| Riverside | 2019 | 74 |
| Station Rd | 2023 | 23 |

## How requests reach you

Customers of the report (Noor, the managers) send messages. They are in [`inbox/`](inbox/). A message is not yet an issue: it is in the customer's words, it mixes what they want with how they guess it should be done, and it never says how anyone would check the result. Turning a message into an issue that a teammate or an agent can act on is your job.
