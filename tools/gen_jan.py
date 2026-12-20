"""Generate the 3-31 Jan 2027 posts (January monthly run).

Usage: python3 -I gen_jan.py <abs src dir>
Then render with render.py. Prefix: j<NN> = post number in the January plan.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from post_helpers import (BLUE, VIOLET, TEAL, TEAL_LT, OFF, INK, page, cover, step, cta, card, footer,  # noqa: E402,F401
                          L, textcover, listslide, p, single, scripture, quiz, repsat, REP_LAST, option, BASE, star, top)

OUT = sys.argv[1]
DFC_ASK = ("Every third video on Worsship is a Daily Faith Challenge. Email your question to "
           "support@worsship.com and tell us how you'd like to be credited.")
f = {}

# j01 Sun 3 Jan: first Sunday of 2027
f["j01-1"] = page("First Sunday 1", scripture("1 / 3", "FIRST SUNDAY OF 2027",
                                              "Forgetting what is behind and straining toward what is ahead, I press on toward the goal.",
                                              "Philippians 3:13-14 (NIV)", "A new year. The same faithful God."))
f["j01-2"] = page("First Sunday 2", listslide("2 / 3", "Three ways to start the year with God", [
    card("1", "Give Him the first minutes", "Pray before you plan your day"),
    card("2", "Pick one verse for the year", "Write it where you'll see it"),
    card("3", "Find your church family", "Be planted, not just present"),
]))
f["j01-3"] = page("First Sunday 3", cta("3 / 3", *REP_LAST))

# j02 Mon 4 Jan: first video ideas for every lane
f["j02-1"] = page("First video ideas 1", textcover("1 / 4", "NEW YEAR, NEW VOICE", "Your first video of 2027.",
                                                   "Five ideas you can film this week, whatever you create about."))
f["j02-2"] = page("First video ideas 2", listslide("2 / 4", "Pick one lane, film one idea", [
    card("✝", "Faith", "The verse you're carrying into 2027"),
    card("₦", "Finance", "One money habit worth starting in January"),
    card("♥", "Health", "A simple rhythm of rest and movement"),
    card("↗", "Career", "Working with excellence, as for the Lord"),
    card("∞", "Family", "A new tradition for your home this year"),
]))
f["j02-3"] = page("First video ideas 3", listslide("3 / 4", "Keep it simple", [
    card("1", "One message", "Short and clear beats long and busy"),
    card("2", "Your phone is enough", "Face the light, keep it steady"),
    card("3", "Add a scripture reference", "Anchor what you share in the Word"),
]))
f["j02-4"] = page("First video ideas 4", cta("4 / 4", "Built for the audience of One.", "Post your first video this week.",
                                             "Every part of life, through a Christian lens. There's room for your voice on Worsship.", "Join Worsship"))

# j03 Wed 6 Jan: upload tutorial
f["j03-1"] = page("Upload 2027 1", cover("1 / 5", "UPLOAD TUTORIAL",
                                         f'Your first video of <span style="color: {TEAL_LT}">2027</span>, step by step',
                                         "From your camera roll to the Worsship feed in three steps.",
                                         L("up-full"), "The Worsship upload screen titled Share your Light"))
f["j03-2"] = page("Upload 2027 2", step("2 / 5", "1", "Tap Upload, then Video",
                                        "MP4, MOV or WebM, up to 500 MB. You can also post a photo or a carousel.",
                                        L("up-type"), "Upload screen with Video, Photo and Carousel options", width=720))
f["j03-3"] = page("Upload 2027 3", step("3 / 5", "2", "Add a caption and scripture",
                                        "Write a short reflection, then add a reference like Philippians 3:14.",
                                        L("up-caption"), "Reflection caption and scripture reference fields", width=900))
f["j03-4"] = page("Upload 2027 4", step("4 / 5", "3", "Pick background music",
                                        "Browse the Music Library by worship mood, then publish. You can keep browsing while it uploads.",
                                        L("up-music"), "Add background music field", width=900))
f["j03-5"] = page("Upload 2027 5", cta("5 / 5", "Share your Light.", "Done is better than perfect.",
                                       "Get Worsship and post your first video of the year this week.", "Post a video"))

# j04 Fri 8 Jan: New Year Bible quiz (Daily Faith Challenge #1)
f["j04-1"] = page("New year quiz 1", quiz("New year quiz.", "In Lamentations 3:22&#8209;23, what is new every morning?",
                                          ["Manna", "His compassions", "The law", "The temple offerings"],
                                          "Comment A, B, C or D. Answer on the next slide."))
f["j04-2"] = page("New year quiz 2", cta("2 / 2", "Answer: B, His compassions (Lamentations 3:22-23).",
                                         "Got a question that would stretch us?", DFC_ASK, "Play today's challenge"))

# j05 Sat 9 Jan
f["j05"] = page("Rep your church 9 Jan", repsat("New year, same Sunday joy.", "Rep your church tomorrow.",
                                                "Snap a photo at service and turn it into your Sunday Worship Frame."))

# j06 Sun 10 Jan: plans
f["j06-1"] = page("Plans 1", scripture("1 / 3", "PLANNING THE YEAR",
                                       "Commit to the LORD whatever you do, and he will establish your plans.",
                                       "Proverbs 16:3 (NIV)", "Your 2027 plans are safest in His hands."))
f["j06-2"] = page("Plans 2", listslide("2 / 3", "Three ways to commit your plans", [
    card("1", "Pray over the list", "Bring each goal to God by name"),
    card("2", "Hold them loosely", "Be ready for Him to redirect"),
    card("3", "Take the first step", "Faith moves, even when it's small"),
]))
f["j06-3"] = page("Plans 3", cta("3 / 3", *REP_LAST))

# j07 Mon 11 Jan: three video formats
f["j07-1"] = page("Video formats 1", textcover("1 / 4", "CREATOR TIPS", "Three formats any creator can start with.",
                                               "Not sure what to post? Start with one of these."))
f["j07-2"] = page("Video formats 2", listslide("2 / 4", "1. The one tip", [
    card("✓", "Teach one thing", "One budgeting tip, one prayer habit, one career lesson"),
    card("⏱", "Keep it short", "Say it, show it, close with a scripture"),
    card("?", "End with a question", "Invite people to reply in the comments"),
]))
f["j07-3"] = page("Video formats 3", listslide("3 / 4", "2. The story and 3. The question", [
    card("✎", "The story", "Where you were, what God did, where you are now"),
    card("?", "The question", "Answer something people keep asking you"),
    card("↻", "Repeat what works", "Make it a weekly series"),
]))
f["j07-4"] = page("Video formats 4", cta("4 / 4", "Save this for your next idea.", "Your expertise is ministry.",
                                         "Film one format this week, then tap Upload on Worsship and share it.", "Start creating"))

# j08 Wed 13 Jan: Sunday Worship Frame tutorial
f["j08-1"] = page("Worship Frame 1", cover("1 / 5", "SUNDAY WORSHIP FRAME",
                                           f'Rep your <span style="color: {TEAL_LT}">church</span> every Sunday',
                                           "Turn your Sunday photo into a frame with your church's name on it.",
                                           L("sw-result"), "A finished Sunday Worship Frame with filter options and Save and Share buttons"))
f["j08-2"] = page("Worship Frame 2", step("2 / 5", "1", "Find your church",
                                          "Go to Profile, then Your Achievements, and search for your church. Not listed? Add it.",
                                          L("sw-search"), "Sunday Worship Frame church search with a list of churches", width=760))
f["j08-3"] = page("Worship Frame 3", step("3 / 5", "2", "Pick a frame style",
                                          "Royal Purple, Golden Sunday or Pure Light. Then choose your Sunday photo.",
                                          L("sw-style"), "Frame style options and a Choose your Sunday photo button", width=620))
f["j08-4"] = page("Worship Frame 4", step("4 / 5", "3", "Add a filter, then save or share",
                                          "Your photo is processed on your phone and never uploaded to our servers.",
                                          L("sw-result"), "Finished frame with filters, frame colours, Save and Share", width=380))
f["j08-5"] = page("Worship Frame 5", cta("5 / 5", "Save this for Sunday.", "Tag @worsship_official",
                                         "Post your frame after service and tag us. We'd love to see where you worship.", "Make your frame"))

# j09 Fri 15 Jan: habit question
f["j09"] = page("Habit question", quiz("Be honest.", "Which faith habit are you building this year?",
                                       ["Daily Bible reading", "Prayer journaling", "Fasting", "Something else (tell us!)"],
                                       "Comment A, B, C or D"))

# j10 Sat 16 Jan
f["j10"] = page("Rep your church 16 Jan", repsat("Sunday's almost here.", "Snap it. Frame it. Rep it.",
                                                 "Take a photo at service tomorrow and make your Sunday Worship Frame."))

# j11 Sun 17 Jan: the Word
f["j11-1"] = page("Word 1", scripture("1 / 3", "STAYING IN THE WORD",
                                      "Your word is a lamp for my feet, a light on my path.",
                                      "Psalm 119:105 (NIV)", "January resolutions fade. His Word keeps lighting the way."))
f["j11-2"] = page("Word 2", listslide("2 / 3", "Three ways to stay in the Word", [
    card("1", "Read a little, daily", "One chapter beats none"),
    card("2", "Answer one question a day", "Try the Daily Faith Challenge on Worsship"),
    card("3", "Talk about it", "Share what you read with a friend"),
]))
f["j11-3"] = page("Word 3", cta("3 / 3", *REP_LAST))

# j12 Mon 18 Jan: audience of One
f["j12-1"] = page("Audience of One 1", textcover("1 / 4", "FOR CREATORS", "When the numbers are small.",
                                                 "Four reminders for every creator who started this January.", size=104))
f["j12-2"] = page("Audience of One 2", scripture("2 / 4", "REMEMBER WHO IT'S FOR",
                                                 "Whatever you do, work at it with all your heart, as working for the Lord.",
                                                 "Colossians 3:23 (NIV)", "You create for the audience of One."))
f["j12-3"] = page("Audience of One 3", listslide("3 / 4", "Four reminders", [
    card("1", "One person matters", "A single view can be someone's answered prayer"),
    card("2", "Faithful beats viral", "Keep the rhythm you can sustain"),
    card("3", "Small is a beginning", "Every creator starts with a first video"),
    card("4", "Your story is yours", "Nobody else can tell it"),
]))
f["j12-4"] = page("Audience of One 4", cta("4 / 4", "Built for the audience of One.", "Keep creating.",
                                           "Tag a creator who needs this reminder today.", "Join Worsship"))

# j13 Wed 20 Jan: Daily Faith Challenge tutorial (DFC #2)
f["j13-1"] = page("DFC 2027 1", cover("1 / 4", "DAILY FAITH CHALLENGE",
                                      f'One Bible question a day for <span style="color: {TEAL_LT}">2027</span>',
                                      "A small daily habit, right in your feed.",
                                      L("ch-full"), "A Daily Faith Challenge question with four answer options"))
f["j13-2"] = page("DFC 2027 2", step("2 / 4", "1", "Find it in your feed",
                                     "It appears every third video. You can also open it from your notifications.",
                                     L("ch-q"), "Challenge question with options A to D", width=640))
f["j13-3"] = page("DFC 2027 3", step("3 / 4", "2", "Answer, then keep your streak",
                                     "Read why the answer is right and come back tomorrow to grow your streak.",
                                     L("ch-streak"), "A correct answer with a 1 Day Streak badge", width=420))
f["j13-4"] = page("DFC 2027 4", cta("4 / 4", "Got a question that would stretch us?", "Write a future challenge.",
                                    "Email your question to support@worsship.com and tell us how you'd like to be credited.",
                                    "Play today's challenge"))

# j14 Fri 22 Jan: Joshua quiz (DFC #3)
f["j14-1"] = page("Joshua quiz 1", quiz("Bible quiz.", "Who was told &ldquo;Be strong and courageous&rdquo; as he took over from Moses?",
                                        ["Caleb", "Joshua", "Aaron", "Gideon"], "Comment A, B, C or D. Answer on the next slide."))
f["j14-2"] = page("Joshua quiz 2", cta("2 / 2", "Answer: B, Joshua (Joshua 1:9).", "Got a question that would stretch us?",
                                       DFC_ASK, "Play today's challenge"))

# j15 Sat 23 Jan
f["j15"] = page("Rep your church 23 Jan", repsat("See you at church.", "Rep your church tomorrow.",
                                                 "Your Sunday photo, your church's name, one frame. Make it and tag us."))

# j16 Sun 24 Jan: seek first
f["j16-1"] = page("Seek first 1", scripture("1 / 3", "PRIORITIES",
                                            "But seek first his kingdom and his righteousness, and all these things will be given to you as well.",
                                            "Matthew 6:33 (NIV)", "What comes first sets the shape of everything else."))
f["j16-2"] = page("Seek first 2", listslide("2 / 3", "Three ways to seek Him first", [
    card("1", "First in your day", "Prayer before your phone"),
    card("2", "First in your week", "Make Sunday worship non-negotiable"),
    card("3", "First in your giving", "Generosity before spending"),
]))
f["j16-3"] = page("Seek first 3", cta("3 / 3", *REP_LAST))

# j17 Mon 25 Jan: invite a creator
f["j17-1"] = page("Invite 1", textcover("1 / 4", "KNOW A CREATOR?", "Someone you know should be creating.",
                                        "The friend who always gives the best advice. The one who teaches, sings or encourages.", size=96))
f["j17-2"] = page("Invite 2", listslide("2 / 4", "Invite them to Worsship", [
    card("1", "Open Invite Friends", "Your invite page in the app"),
    card("2", "Share your link or QR code", "Your referral code is your username"),
    card("3", "Send it your way", "Message, WhatsApp or any app you use"),
]))
f["j17-3"] = page("Invite 3", listslide("3 / 4", "Every lane is welcome", [
    card("✝", "Faith and Bible", "Devotionals, worship, testimonies"),
    card("₦", "Money and career", "Wisdom for work and finances"),
    card("♥", "Health and family", "Wellbeing, marriage, parenting"),
    card("♪", "The arts", "Music, poetry, skits"),
]))
f["j17-4"] = page("Invite 4", cta("4 / 4", "Tag them in the comments.", "Bring a creator with you.",
                                  "Every part of life, through a Christian lens.", "Invite a friend"))

# j18 Wed 27 Jan: feed tutorial
f["j18-1"] = page("Feed 1", cover("1 / 4", "FEED TUTORIAL",
                                  f'Your Worsship feed, <span style="color: {TEAL_LT}">explained</span>',
                                  "What each button does, and how to bless a creator you love.",
                                  L("o-feed-full"), "The Worsship home feed with Word for Today and a worship video"))
f["j18-2"] = page("Feed 2", step("2 / 4", "1", "Like, say Amen, comment",
                                 "Tap the heart to like, the praying hands to say Amen, and the bubble to comment.",
                                 L("o-feed-low2"), "A video in the feed with Like, Amen, comment, gift, share and report buttons", width=520))
f["j18-3"] = page("Feed 3", listslide("3 / 4", "Then go further", [
    card("★", "Gift", "Support the creator directly"),
    card("↗", "Share", "Send it on, or save it to your library"),
    card("⚑", "Report", "Flag anything that doesn't belong"),
]))
f["j18-4"] = page("Feed 4", cta("4 / 4", "Your next favourite creator is waiting.", "Open your feed.",
                                "Watch, say Amen and encourage someone today.", "Open Worsship"))

# j19 Fri 29 Jan: Bible character
f["j19"] = page("Bible interview", quiz("Just for fun.", "Which Bible character would you love to interview?",
                                        ["David", "Esther", "Paul", "Ruth"], "Comment A, B, C or D, and your first question"))

# j20 Sun 31 Jan: one month in
f["j20-1"] = page("One month 1", scripture("1 / 3", "ONE MONTH INTO 2027",
                                           "Let us not become weary in doing good, for at the proper time we will reap a harvest if we do not give up.",
                                           "Galatians 6:9 (NIV)", "If January was slower than you hoped, keep going."))
f["j20-2"] = page("One month 2", listslide("2 / 3", "Before February begins", [
    card("1", "Celebrate one win", "However small, thank God for it"),
    card("2", "Adjust, don't quit", "Change the plan, keep the goal"),
    card("3", "Ask for help", "Who can walk with you this month?"),
]))
f["j20-3"] = page("One month 3", cta("3 / 3", *REP_LAST))

for k, html in f.items():
    with open(os.path.join(OUT, f"{k}.dc.html"), "w") as fh:
        fh.write(html)
print(" ".join(f"{k}.dc.html" for k in f))
