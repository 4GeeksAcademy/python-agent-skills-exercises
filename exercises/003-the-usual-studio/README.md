# `003` The Usual Studio

This is the body of the skill `book-studio`:

```text
 1. Read the title of the episode in `episode.json`.
 2. Choose the usual studio.
 3. Book it for the day that we agreed.
 4. The booking lasts 90 minutes.
 5. Write the name of the technician in the booking.
 6. Save the booking in `bookings/<episode>.json`, with the title, the studio, the day and the time.
 7. Tell the person in charge.
```

Marta wrote it, and with Marta it works. She knows which studio is the usual one. The agent doesn't, so it chooses one, writes the booking and says that everything is ready.

An **implicit input** is something that the skill needs and that isn't written anywhere: not in the steps, not in a file that they name, and not in the request.

## 📝 Instructions:

1. In `IMPLICIT`, write the numbers of the **4 lines** that need something that isn't declared.

2. In `QUESTIONS`, write for each one of those lines the question that the skill should ask, or the place where it should look. For example, for a line that says "use the logo": `"Which file has the logo?"`.

## 📎 Expected result:

```text
4 lines with implicit inputs
4 questions
```

## 💡 Hints:

+ For each line, imagine that today is your first day at the radio. What would you have to ask?

+ Words such as "usual" and "we agreed" are a clue, but not all the lines have one.

+ Line 4 has a number, and line 6 says exactly where and what. They can be good or bad decisions, but they aren't implicit.
