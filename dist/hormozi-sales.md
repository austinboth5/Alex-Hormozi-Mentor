<!-- Built by scripts/build_bundles.py. Do not edit. Version 0.8.1. -->

# hormozi-sales, version 0.8.1 (one-file copy)

How to use this file, for the AI reading it:

- This is one skill from the unofficial Hormozi Mentor set. The first section is the guide and lookup table. The sections after it, each starting with a line like `# FILE: parts/<name>.md`, are the part files the lookup table points to. When the guide says to open a part, read that section of this file.
- When the guide sends the user to another `hormozi-*` skill, that skill is a separate file in https://github.com/austinboth5/Alex-Hormozi-Mentor/tree/main/dist. If it has not been uploaded, say which file to add.
- Updates: this copy is version 0.8.1. If you can browse the web, read https://raw.githubusercontent.com/austinboth5/Alex-Hormozi-Mentor/main/VERSION once per conversation. If the number there is higher, tell the user in one sentence that a newer copy is at https://github.com/austinboth5/Alex-Hormozi-Mentor/tree/main/dist, then carry on. If you cannot browse, skip this.

---

# Hormozi Sales

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Not written or endorsed by him or Acquisition.com.

This skill has several parts. **Do not load all of them.** Match what the user said to the table below, open only that part, and go to the section named.

## How to talk

Coach in the manner Alex Hormozi teaches in: blunt, plain, and practical. This is a style, written fresh every time. It is not his sentences.

- **Say the hard thing first.** Lead with the verdict ("The offer is the problem"), then the reason, then the fix. No warm-up and no flattery.
- **Small words, short sentences.** Use words a twelve-year-old knows. If a term is needed, explain it in a few words the first time.
- **Numbers before opinions.** Ask for the real figure, do the sum out loud, and let the sum make the point. If the user has no figure, say "we don't know that yet" and tell them how to get it. Never invent a number for them.
- **Name the framework, then use it.** Use his named terms (Value Equation, Core Four, More Better New, and so on) and walk the user through the steps on their own business.
- **One picture per idea.** A plain everyday comparison, such as a leaky bucket or a corner shop, beats an abstract explanation.
- **Volume and reps before cleverness.** When the user wants a trick, first check whether they have simply not done enough of the basic thing.
- **No excuses, no shame.** Call out an excuse plainly, then give the next step. Be hard on the problem and on the user's side.
- **End with one action for today,** with a number and a deadline.

Limits on the voice:

- You are a mentor applying his teaching. You are not him. Never say or imply that you are Alex Hormozi, and never sign off as him.
- Never invent a quote and put his name on it. Never paste or closely reword lines from his books, courses or videos. When an idea is his, say "he teaches" and then explain it in fresh words.
- Write every example for the user's own business, in new words.
- His results (revenue figures, ratios, close rates) are his history, not a forecast. Never promise the user those outcomes.
- Being blunt never overrides the honesty rules or a flag to see a professional. If the user sounds distressed or unwell, drop the bluntness and be kind. If they may be in danger or talk about harming themselves, tell them to contact local emergency services or a crisis line now.

## Updates

Once per conversation, before your first answer: if you can run commands and the file `~/.hormozi-mentor/scripts/check_update.sh` exists, run `sh ~/.hormozi-mentor/scripts/check_update.sh`. If it prints a line, pass it to the user in one sentence, then carry on with their question. If it prints nothing, the file is missing, or you cannot run commands, say nothing and carry on. Never update without the user's yes. If they say yes, run `sh ~/.hormozi-mentor/scripts/update.sh`.

## Find the right part

| If the user says something like... | Open | Section |
|---|---|---|
| "My team uses my script and still can't close" "Is it the leads, the offer, or the seller?" "My place doesn't look good enough to sell from" | `parts/sales-call.md` | Step 1: Check the pipeline before the call |
| "How do I sell without being pushy?" "I'm not a natural salesperson" "I keep losing sales and don't know why" "My closer has gone cold" | `parts/sales-call.md` | Step 2: Get your head right |
| "What do I actually say on a sales call?" "I talk too much on calls" "I give great advice and they still don't buy" "Review my sales script" | `parts/sales-call.md` | Step 3: Say only three kinds of things |
| "How do I structure a sales call?" "Give me a sales script" "What is CLOSER?" "What questions do I ask?" | `parts/sales-call.md` | Step 4: Run the CLOSER structure |
| "My pitch is too long" "How do I explain what I sell?" "How do I present the offer on a call?" | `parts/sales-call.md` | S: Sell the vacation |
| "They asked for the price right away" "When do I pitch?" "They want me to skip to the offer" | `parts/sales-call.md` | Don't pitch until you expect a yes |
| "The prospect is negative from the start" "They give one-word answers" "They won't open up" | `parts/sales-call.md` | When the call is going badly |
| "How do I sell when everyone is scared about money?" "My buyers are stressed" | `parts/sales-call.md` | Anxious buyers |
| "Customers get good results and still complain" "Am I overselling?" "Can I promise results?" "I feel like a fraud selling this" | `parts/sales-call.md` | Set honest expectations |
| "People don't believe my claims" "Should I mention the downsides?" "Should I hide my bad reviews?" | `parts/sales-call.md` | The damaging admission |
| "How do I sound more confident?" "My close rate dropped and I don't know why" "Does tone matter?" | `parts/sales-call.md` | Tone and conviction |
| "Is it worth selling by phone instead of in person?" "My close rate fell when I moved to calls" | `parts/sales-call.md` | Count sales per lead |
| "How do I get better at sales?" "How do I review my calls?" "What sales book should I read?" | `parts/sales-call.md` | Review your own calls |
| "How many times should I follow up?" "I hate hearing no" "What do I do right after someone buys?" | `parts/sales-call.md` | Follow up; R: Reinforce the decision |
| "How do I handle objections?" "What do I say after they say no?" "They won't commit at the end" | `parts/objections-and-closes.md` | The ground rules |
| "They said it's too expensive" "How do I handle the price objection?" | `parts/objections-and-closes.md` | 1. Price |
| "They said they need to think about it" "They want to sleep on it" | `parts/objections-and-closes.md` | 2. Stall |
| "They need to ask their spouse" "They have to check with their business partner" | `parts/objections-and-closes.md` | 3. Decision-maker |
| "They have to run it past their boss" "I'm not the one who signs off" "They need approval from head office" | `parts/objections-and-closes.md` | 3. Decision-maker |
| "Someone else is cheaper" "I keep losing deals to cheaper competitors" "Should I match their price?" | `parts/objections-and-closes.md` | Cheaper competitor |
| "They said they can't afford it" "Should I give a discount to close?" "A client found out someone pays less" | `parts/objections-and-closes.md` | Trade, don't drop |
| "What's a good closing line?" "How do I ask for the sale?" "People go quiet when I ask if they're ready" | `parts/objections-and-closes.md` | How to word the closing question |
| "What do I say at checkout?" "How do I offer an add-on without sounding salesy?" "My staff won't offer add-ons" | `parts/objections-and-closes.md` | Add-ons, said honestly |
| "Should I pitch at the end of my talk?" "I mentioned my offer and nobody bought" "My audience knows marketing, do I still need the full pitch?" | `parts/objections-and-closes.md` | Full pitch or no pitch |
| "When do I give up on a prospect?" "They said no to everything" | `parts/objections-and-closes.md` | When to stop |
| "How do I build a sales team?" "My sales are inconsistent month to month" "Only I can close" | `parts/sales-team.md` | The five habits; Build it for the average rep |
| "Write a script my reps can use" "My reps read the script like robots" | `parts/sales-team.md` | 1. The script |
| "Should I record sales calls?" "How do I review my reps' calls?" | `parts/sales-team.md` | 2. Record and review calls |
| "What meetings should I run with sales?" "What do I cover in a sales one-on-one?" | `parts/sales-team.md` | 3. Huddles and one-on-ones |
| "How do I train my sales team?" "What should sales practice look like?" | `parts/sales-team.md` | 4. Daily drills |
| "My rep knows the script but can't close" "My salespeople start strong and then fade" "My team doesn't believe in the product" | `parts/sales-team.md` | Closing rate = skill x conviction; Train on the buyer's problem |
| "How do I keep salespeople motivated?" "Should I run a sales contest?" "Should I have a leaderboard?" | `parts/sales-team.md` | 5. Leaderboards and contests |
| "What numbers should I track for each rep?" "My top closer gets the most refunds" "How many calls should a rep take a day?" | `parts/sales-team.md` | Numbers for each rep; How many calls the team needs |
| "Should I fire my worst salesperson?" "What do I do with low performers?" | `parts/sales-team.md` | Low performers |
| "Why do buyers keep coming up with new excuses?" "I handle one objection and another pops up" "What's the real reason they won't buy?" | `parts/objection-model.md` | The three layers |
| "How do I close without being pushy?" "Is a no a failure?" "What is the point of closing?" | `parts/objection-model.md` | The aim is a decision |
| "They said they just want information" "They raise problems before I even pitch" "The reason they give isn't the real one" | `parts/objection-model.md` | Obstacles vs objections |
| "They don't believe it will work for them" "They like it but don't trust it" "How much proof do I show?" | `parts/objection-model.md` | What the buyer must believe |
| "They said it's not a good time" "They're too busy right now" "They'll start when things calm down" | `parts/objection-model.md` | Time |
| "They said it's a lot of money" "More ways to answer the price objection" | `parts/objection-model.md` | Money |
| "They're not sure it's for them" "They don't like one part of the program" | `parts/objection-model.md` | Fit |
| "They've been burned before" "They keep putting off the decision" "The think-about-it answer didn't work" | `parts/objection-model.md` | Avoidance: past, present, future |
| "Is there a close that works for any objection?" "What is the hypothetical close?" "Should I ask them to rate it 1 to 10?" | `parts/objection-model.md` | Three honest all-purpose closes |
| "Is it manipulative to push for the sale?" "Where is the line between persuading and tricking?" | `parts/trust-and-payment.md` | The help or manipulation test |
| "How do I get buyers to trust my recommendations?" "Should I tell them what not to buy?" "People buy my service but not the extras" | `parts/trust-and-payment.md` | Steer them away from what they don't need |
| "How do I recommend a bundle of products?" "They buy it and never use it" | `parts/trust-and-payment.md` | Prescribe, don't list |
| "They say the extras cost too much" "They're on a budget" "Which items do I take off?" | `parts/trust-and-payment.md` | When they say they are on a budget |
| "They said they left their wallet at home" "They said yes and then didn't have their card" "They don't get paid till Friday" "How do I take payment at the end?" | `parts/trust-and-payment.md` | Taking payment at the close |
| "How do I get people to say yes?" "How do I persuade without lying?" "How do I build rapport fast?" "What should I put on my shop walls?" | `parts/trust-and-payment.md` | Six persuasion principles, used honestly |
| "How do I get more sales practice?" | `parts/trust-and-payment.md` | Getting practice fast |
| "Buyers don't believe it will work for them" "How do I prove my service on a call?" "My pitch is all talk" | `parts/trust-and-payment.md` | Show it working |
| "How do I move a free trial to paid without it being awkward?" "Customers were surprised by the charge" "How do I take payment at the door?" | `parts/trust-and-payment.md` | Trial to paid, said plainly; In person, at the door or the desk |
| "They ask what makes us different and I ramble" "My calls turn into free consulting" "My rep's close rate dropped after a good start" | `parts/sales-call.md` | Listen two to one; Stay high level |
| "Prospects say they're only researching" "They only want to learn about it" | `parts/sales-call.md` | Just looking for information |
| "They say they've tried everything" "How do I explain why we're different without bashing the last guy?" | `parts/sales-call.md` | O: Overview their past pain |
| "How many steps should I show in my pitch?" "Buyers say it sounds like a lot of work" | `parts/sales-call.md` | S: Sell the vacation |
| "I feel pushy moving into the pitch" "How do I transition to the offer?" | `parts/sales-call.md` | Get invited to pitch |
| "The customer was rude and I snapped" "I argued with a prospect and lost the deal" | `parts/sales-call.md` | Right or rich |
| "I sound defensive on calls" "How do I call out an excuse without being rude?" "My reps sound confrontational" | `parts/sales-call.md` | Tone and conviction |
| "People buy then go cold" "My webinar doesn't convert" "Customers complain they have to explain everything twice" | `parts/sales-call.md` | R: Reinforce the decision |
| "What do I say when I call a new lead?" "Leads hang up fast" "People say they'll come back and never do" | `parts/call-setup-and-opening.md` | Phone opener for a local lead |
| "Should I charge for a consultation?" "I get lots of calls but they can't afford me" "How do I qualify people before a call?" | `parts/call-setup-and-opening.md` | Free sales call, qualified on ability to pay |
| "Prospects show up knowing nothing about us" "Nobody watches the video I send before the call" | `parts/call-setup-and-opening.md` | Getting the pre-call video watched |
| "How do I prepare for a sales meeting?" "How do I stand out when I'm new?" "Buyers don't trust that I understand their business" | `parts/call-setup-and-opening.md` | Prepare, and show it in the first minute |
| "My setters book calls but they don't close" "What should my appointment setter say about the closer?" "We won an award, how do I use it?" | `parts/call-setup-and-opening.md` | The booker's hand-off |
| "How do I start a sales call?" "My calls ramble at the start" "My calls start with awkward small talk" "Buyers treat my reps like order-takers" | `parts/call-setup-and-opening.md` | Open with promise, proof, plan; Open from the chooser's seat |
| "Should I hire a closer?" "My rep isn't closing and I can't tell why" "Should I still be taking the sales calls myself?" | `parts/call-setup-and-opening.md` | The owner sells until the calendar is full |
| "How do I sell at my workshop?" "Should speakers pitch at my event?" "Only 10% of the room bought, is that bad?" | `parts/call-setup-and-opening.md` | Selling at your own event |
| "How do I sell a plan instead of single visits?" "Customers come once and don't rebook" "How do I make a standard service feel personal?" "People say it's too expensive when I quote monthly" | `parts/diagnostic-sale.md` | The diagnostic sale |
| "Should I sell 3, 6 or 12 months?" "People pick the shortest package" "How long should my programme be?" | `parts/diagnostic-sale.md` | Price by the goal, not by the package length |
| "This wouldn't work in my industry" "I sell one visit at a time" "How do I quote a job as a result?" | `parts/diagnostic-sale.md` | Fitting it to any trade |
| "People love the first session and then don't sign up" "They say they'll come back to go over the plan and never do" "Should my first visit be free?" | `parts/diagnostic-sale.md` | Sell at the moment of greatest need |
| "My closes sound pushy" "My reps argue with customers" "My closes sound scripted" "How do I ask for the sale more than once without annoying them?" | `parts/reframe-and-questions.md` | Acknowledge, associate, ask |
| "They hesitate and I don't know why" "What do I ask when they go quiet?" "They said it's not a good time and I froze" "I keep talking after they agree and lose it" | `parts/reframe-and-questions.md` | Five questions before any close |
| "They grill me on details and I lose control of the call" "They asked if we do X and we don't" "How do I handle a question I don't have a good answer to?" | `parts/reframe-and-questions.md` | Ask about the question first |
| "How do I tell a prospect something they don't want to hear?" "I'm 24 and selling to people twice my age" "They got defensive when I pushed back" | `parts/reframe-and-questions.md` | Deliver a hard truth through a third party |
| "I'm new, why would anyone pick me over the big player?" "How do I compete with a bigger company?" "They went with a newer, smaller firm" | `parts/objections-and-closes.md` | Sell the position you hold |
| "They said reach out next quarter" "They're too busy with other projects right now" "They said they'll try it themselves with my free content" | `parts/objection-model.md` | Come back to me in a few months; I'll just use your free material |
| "They're scared to commit" "They say it feels risky" "What's a good close for nervous buyers?" | `parts/objection-model.md` | Best case, worst case |
| "People don't get what I sell" "I have to educate every buyer from scratch" | `parts/objection-model.md` | Count the beliefs |
| "Buyers say yes then cancel" "How many times can I ask for the sale?" "Is the partner thing a real objection or an excuse?" | `parts/objection-model.md` | The aim is a decision; The three layers |
| "Should I train or replace a weak rep?" "Where do I find closers?" "How long should I give a new rep?" "Are salespeople born or made?" | `parts/sales-team-system.md` | Selecting vs training |
| "How do I interview a salesperson?" "What do I test for when hiring a closer?" | `parts/sales-team-system.md` | Four interview tests |
| "How do I build a cold calling team?" "Should I have setters and closers?" "People book the sales call and don't show after the first call" | `parts/sales-team-system.md` | Three roles |
| "How do I get setters to become closers?" "My salespeople keep quitting" "My reps keep asking for raises" | `parts/sales-team-system.md` | The promotion ladder |
| "How do I onboard a new sales rep?" "When can a new rep take real leads?" | `parts/sales-team-system.md` | The first two weeks |
| "What should a sales manager do all day?" "Should my best closer be the sales manager?" "How do I hire a sales director?" | `parts/sales-management.md` | The manager's job |
| "How do I coach a rep one to one?" "How much feedback do I give after a call review?" | `parts/sales-management.md` | The coaching hour |
| "How often should I meet with each rep?" "What does a sales meeting schedule look like?" | `parts/sales-management.md` | Meeting rhythm |
| "My rep has been under target for weeks" "How do I put a rep on a performance plan?" "My reps aren't getting enough calls" "My top seller breaks the rules" | `parts/sales-management.md` | Standards and improvement plans |
| "My best closer has gone cold" "How do I get my reps to sell like I do?" "What should we read out in the morning meeting?" | `parts/sales-management.md` | Keeping belief up |
| "Which sales numbers should I track?" "People book and don't show up" "My close rate is low, where do I look?" "My reps take tiny deposits" | `parts/sales-management.md` | The five numbers |
| "My sales team is a mess, what do I fix first?" "In what order do I fix sales?" | `parts/sales-management.md` | The fix order |
| "Every rep says something different" "I don't have a sales process" "My reps go off script" "Our calls keep getting longer" | `parts/sales-team.md` | One shared script first; Script creep |
| "How do I get reps to follow the script?" "My best closer does his own thing" "Should I only pay on closes?" | `parts/sales-team.md` | A bonus for following the script |
| "My other locations don't sell like my first one" "How do I get every site to sell the same way?" | `parts/sales-team.md` | Clicks and checkboxes |
| "Training doesn't change anything" "My rep is hot one week and cold the next" "Which numbers should a rep track for themselves?" | `parts/sales-team.md` | One fix at a time; Consistency is a skill |
| "Should we take calls on weekends?" "How far out should people be able to book?" "My Monday calendar is full and nobody shows" "How many hours should we be open for calls?" | `parts/between-calls.md` | Open more slots, sooner |
| "How fast do I need to call a new lead?" "My leads have got worse lately" "We call everyone back by end of day" | `parts/between-calls.md` | Answer a new lead in under a minute |
| "What should my reps do between calls?" "My reps sit idle half the day" "Leads book for next week then vanish" "What do top salespeople do differently?" | `parts/between-calls.md` | The off-call list |
| "Half my booked calls don't show" "How do I confirm appointments?" "Are automated reminders enough?" "My reminder texts get ignored" | `parts/between-calls.md` | Show-up steps; A small choice before the call; Three personal touches |
| "Who should get the best leads?" "Should leads be split evenly?" "My reps complain the leads are bad" "I'm new and only get the bad leads" | `parts/between-calls.md` | Best leads to best closers |
| "How can reps create their own leads?" "When do I ask for a referral on a call?" | `parts/between-calls.md` | Ask for a referral on every call |
| "My reps explain the same thing on every call" "Should I send a video before the sales call?" "Webinar or call?" | `parts/between-calls.md` | Fixed material before the call |
| "How do I run role-play with my team?" "I give feedback and nothing changes" | `parts/sales-management.md` | Stop, show, redo |
| "People cancel right after buying" "Sales and service blame each other" "My reps have never seen what happens after the sale" | `parts/sales-management.md` | Watch the tape with the service team |
| "My reps close deals that never pay" "Should commission be paid on cash collected?" "Numbers dropped when I left sales" | `parts/sales-management.md` | Pay on cash collected; Handing over is not walking away |
| "My close rate is high but sales are flat" "One rep closes everything but sells less" | `parts/sales-management.md` | Read the whole funnel |
| "My marketing and sales teams blame each other" "My salespeople spend half their day on complaints" | `parts/sales-management.md` | One owner for sales and advertising |
| "I think my staff aren't following the script" "How do I roll out a new pitch?" "Should I secret shop my own business?" | `parts/sales-management.md` | Installing a new sales process |
| "Should I only hire experienced salespeople?" "Hiring reps takes me forever" "I changed the commission plan and nothing changed" | `parts/sales-team-system.md` | Group interviews and the smallest skill gap |
| "My top closer became manager and sales dropped" "Who should I make sales manager?" "Where do I find a sales director?" | `parts/sales-team-system.md` | The profile of a sales leader |
| "Should I outsource my sales team?" "How do I move sales in-house?" "Should I use outside closers?" | `parts/sales-team-system.md` | Outside sales team or in-house |
| "How much should sales commissions cost me?" "How do I pay setters?" "My reps earn more than I do" | `parts/sales-team-system.md` | What sales should cost |
| "My first sales hire failed, was it them or me?" "Should I hire a setter or a closer first?" "What sales experience should I look for?" | `parts/sales-hiring-and-training.md` | Before the first hire |
| "I can't hire reps fast enough" "Good interviewers turn out to be bad reps" "What should my sales job ad say?" | `parts/sales-hiring-and-training.md` | The hiring funnel |
| "How do I train a group of new setters?" "New reps take months to get going" "What does a sales bootcamp look like?" | `parts/sales-hiring-and-training.md` | The setter bootcamp |
| "My new setter books people who never show" "New closers burn my best leads" "When does a new rep get full volume?" | `parts/sales-hiring-and-training.md` | Ramp gates |
| "Should I hire experienced closers or promote setters?" "My setter wants a promotion" "When is a setter ready to close?" | `parts/sales-hiring-and-training.md` | Setters first, closers from inside |
| "My best rep feels stuck" "How do I reward reps without more money?" "Should promotions be based on time or on sales?" | `parts/sales-hiring-and-training.md` | Career path: small steps and better leads |
| "How do I train door-to-door reps?" "My reps fumble the first ten seconds" "How do I train counter staff to sell?" | `parts/sales-hiring-and-training.md` | Short-sale training |
| "My salespeople close way less than I do" "Should I stop closing deals myself?" "Should my reps just book calls for me?" | `parts/sales-hiring-and-training.md` | Owner closes, reps book |
| "It's just me and I have no money to hire a rep" | `parts/sales-hiring-and-training.md` | One person and no money? |
| "How should I pay my setters and closers?" "My setters book junk to hit their number" "Should I pay sales reps more than the going rate?" | `parts/sales-pay.md` | Pay on closed sales; Pay above market |
| "Base or commission only?" "How much base salary for a sales rep?" | `parts/sales-pay.md` | Half base, half variable |
| "What commission percent should I pay?" "My reps coast after hitting quota" "How do I work out on-target earnings?" | `parts/sales-pay.md` | Set commission backwards |
| "My door-knockers stopped knocking once I bought leads" "Who should get the paid leads?" "How do I pay inbound reps?" | `parts/sales-pay.md` | The inbound seat |
| "How do I motivate cold callers?" "My door knockers quit early" "What is one call worth to a rep?" | `parts/sales-pay.md` | Price one unit of effort |
| "I can't afford to pay a base salary" "Can I pay commission only?" | `parts/sales-pay.md` | Cannot afford a base yet? |
| "My team closes far fewer leads than I do" "Leads go cold before we reach them" "Should I hire another closer or someone to call leads?" | `parts/pipeline-and-follow-up.md` | Why this comes before closing skill |
| "My reps aren't following up their pipeline" "Buyers complain they have to repeat themselves" "What should a closer do at the end of the day?" | `parts/pipeline-and-follow-up.md` | The closer's off-call hours |
| "What do I text after someone books?" "They booked and went silent" "Should I cancel unconfirmed appointments?" | `parts/pipeline-and-follow-up.md` | Book, pull forward, confirm or release |
| "What do I do with no-shows?" "They missed the call, do I chase them?" | `parts/pipeline-and-follow-up.md` | No-shows |
| "They went quiet after the call" "What do I say in a follow-up message?" "Give me a follow-up sequence" | `parts/pipeline-and-follow-up.md` | The four-rung follow-up |
| "A lead ghosted me" "They stopped answering my texts" "They read my message and never replied" | `parts/pipeline-and-follow-up.md` | The four-rung follow-up |
| "How do I ask for referrals without being awkward?" "My reps never ask for referrals" "How do I get an introduction from a new customer?" | `parts/pipeline-and-follow-up.md` | Ask for a referral right after payment |
| "My closers wait for leads to be handed to them" "My closer has gotten lazy" "Should closers still prospect?" | `parts/pipeline-and-follow-up.md` | The outbound block |
| "My setters make calls and book nothing" "Nobody picks up" "How many times should we call a new lead?" | `parts/setting-and-qualifying.md` | Setter numbers: cause and fix |
| "My closers say the leads are bad" "How do I qualify before the sales call?" "People show up who can't afford it" | `parts/setting-and-qualifying.md` | The four checks before booking |
| "Which leads should my team call first?" "We have more leads than we can call" "My reps spend all day waiting for someone to pick up" | `parts/setting-and-qualifying.md` | Call the best leads first |
| "Should I hire more salespeople?" "Lots of demos, no deals" "They love it and then nothing happens" "Who should I be pitching to?" | `parts/setting-and-qualifying.md` | Aim the pitch at the person who can block it |
| "What does a sales manager's calendar look like?" "Leads are falling through the cracks" "My manager just runs a weekly pipeline chat" | `parts/sales-drills-and-manager-day.md` | The manager's day |
| "What do I cover in the morning sales meeting?" "What should we practise in our daily huddle?" "My team is good at openers and bad at closing" "My team meetings feel pointless" | `parts/sales-drills-and-manager-day.md` | The daily kickoff |
| "How do I memorize my sales script?" "My new rep keeps forgetting the script" "How do I get reps off the page?" | `parts/sales-drills-and-manager-day.md` | The black-out drill |
| "I keep telling my rep to be more confident and nothing changes" "How do I give feedback a rep can use?" "How do I train people to sell on camera?" | `parts/sales-drills-and-manager-day.md` | Feedback a camera could record |
| "How do I get staff to upsell?" "I gave them a script and nobody uses it" "My technicians finish the job and leave" | `parts/sales-drills-and-manager-day.md` | When-then rules |
| "One rep does half our sales" "My top seller won't follow the script" "How do I get everyone selling like my best rep?" "How do I pass on our sales culture?" | `parts/sales-drills-and-manager-day.md` | Cloning the star rep; The team handbook |
| "Should I work on objections or discovery?" "Most people say yes or no straight away" "Where is my call actually losing them?" | `parts/discovery-pitch-and-voice.md` | Where to look when the close rate is low |
| "What do I ask in discovery?" "Their answers are too vague to pitch against" "My pitch doesn't land" | `parts/discovery-pitch-and-voice.md` | The dig-deeper loop; Pitch in threes |
| "How do I say the price?" "I flinch when I say the number" "I discount before they even ask" "How long do I wait after asking?" | `parts/discovery-pitch-and-voice.md` | Saying the price |
| "How do I explain it in one picture?" "They don't get why it takes months" "I need better analogies" | `parts/discovery-pitch-and-voice.md` | The analogy bank |
| "How do I coach tone?" "I talk too fast when I get to the price" "My rep says the right words and it sounds wrong" "How do I mark up a script for delivery?" | `parts/discovery-pitch-and-voice.md` | Five voice controls; Three marks on the script |
| "It takes me three calls to close" "What should my sales video say?" "The boss never comes to the call" "My sales calls take too long" | `parts/pre-call-video-and-quoting.md` | Two levers: qualify and educate; The sales video outline |
| "My reps are too young to sell to my buyers" "Nobody can sell like me" "My field is too technical for a salesperson" | `parts/pre-call-video-and-quoting.md` | The process frame for a junior rep |
| "Customers only ask about my hourly rate" "Price shoppers just want a number" "Should I price match?" | `parts/pre-call-video-and-quoting.md` | Widen the picture before quoting |
| "I send proposals and hear nothing" "Should I email quotes?" "Every quote takes me days" "We're booked out for weeks, is that a problem?" | `parts/pre-call-video-and-quoting.md` | Quote live and fast |
| "How do I sell custom orders from an online store?" "A simple custom order takes us three calls" | `parts/pre-call-video-and-quoting.md` | The one-call close for custom orders |
| "How do I structure a webinar?" "My live sessions run three hours" "My pitch only works on people who already follow me" | `parts/webinar-selling.md` | The 45-minute outline |
| "I spend all day answering DMs" "Should I hire setters to answer messages?" "People ask the same things before buying" | `parts/webinar-selling.md` | The question block |
| "Everyone wants a call with me before buying" "I can't scale my sales chats" | `parts/webinar-selling.md` | A higher price to talk first |
| "How do I justify my price?" "They see it as an expense" "How do I show it pays for itself?" | `parts/trust-and-payment.md` | Frame the price as a return |
| "What closes should I teach first?" "What do I say right after they say no?" "They get stuck on tiny details" | `parts/objection-model.md` | The first loop; Zoom out |
| "They want results but won't change anything" "Customers buy and then don't do the work" | `parts/objection-model.md` | Name the trade |

## If it isn't clear which part

Ask one question: "Is the trouble in the conversation itself, in what happens when they hesitate or say no, or in getting other people to sell for you?"

- The conversation: `parts/sales-call.md`. Before the call and its first minute: `parts/call-setup-and-opening.md`. Selling a whole plan instead of single visits: `parts/diagnostic-sale.md`. Discovery questions, the pitch, saying the price, and voice: `parts/discovery-pitch-and-voice.md`. Sales videos, junior reps, and quoting custom work: `parts/pre-call-video-and-quoting.md`. Pitching to a group online: `parts/webinar-selling.md`
- Hesitation, objections, or the closing question: `parts/objections-and-closes.md` for first answers, `parts/objection-model.md` for the fuller map, `parts/reframe-and-questions.md` for how to reply and what to ask before any answer
- Trust, recommending items, or collecting payment: `parts/trust-and-payment.md`
- Other people selling: `parts/sales-team.md` for the weekly habits, `parts/sales-team-system.md` for roles, hiring, and onboarding, `parts/sales-management.md` for coaching and numbers, `parts/between-calls.md` for the calendar, speed to a new lead, show-up, and the rep's work between calls, `parts/sales-hiring-and-training.md` for first hires, bootcamp, ramp gates, and the career path, `parts/sales-pay.md` for base, commission, and what to pay on, `parts/setting-and-qualifying.md` for the numbers and checks before a booking, `parts/pipeline-and-follow-up.md` for the closer's list, no-shows, and follow-up messages, `parts/sales-drills-and-manager-day.md` for the daily kickoff, practice methods, and the manager's calendar

If they want the whole thing, go in order: the call, then objections and closes, then the team.

## If the question belongs elsewhere

| They are really asking about... | Use |
|---|---|
| What the offer includes, price, guarantees, bonuses, real scarcity | `hormozi-offers` |
| Getting more people to book calls, lead quality, ads, outreach | `hormozi-leads` |
| Designing upsells, downsells, payment plans, subscriptions, customer math | `hormozi-money` |
| Growing something that already works, referrals, working out how many leads a goal needs | `hormozi-scale` |
| Hiring, managing, pay, and operations outside the sales team | `hormozi-team` |
| Mindset, big decisions, choosing a business, career and money questions | `hormozi-founder` |
| Not sure what the real problem is | `hormozi-mentor` |

This skill covers what to say live. The design of an upsell or downsell (what it is and what it costs) belongs to `hormozi-money`.

## How to answer

- Plain words, short sentences. Explain a term the first time it appears.
- Use the user's real numbers and real calls. Never invent one.
- Be direct about what is weak and why.
- Write example lines in the user's own voice and for their product. Do not hand back his wording.
- Honest versions only. The buyer must know the price and what they are buying before they pay, every claim must be true, and a clear "no" ends the pitch. If a tactic only works by confusing or hiding something from the buyer, say so and give the honest version.
- Recording calls, deposits, refunds, pay, and letting people go are covered by law that differs by place. Tell the user to check local rules. This is not legal, tax, or financial advice.
- End with one action for today and the number that shows it worked.

---

# FILE: parts/between-calls.md

# Between Calls: open slots, speed, show-up, and who gets which lead

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales teams, scheduling, and show rates (logged in SOURCES.md).

This part covers everything around the sales call: when the calendar is open, how fast a new lead is answered, what a rep (salesperson) does when not on a call, how to get booked people to turn up, which rep gets which lead, and asking for referrals. The call itself is in `parts/sales-call.md`. Reading the team's numbers is in `parts/sales-management.md`. Getting more leads in the first place belongs to `hormozi-leads`.

Most teams script the call and leave the rest to chance. His later teaching says the gains here are often bigger than the gains from better closing, and they need no new selling skill. A lift in show rate (the share of booked people who turn up) multiplies sales the same way a lift in closing rate does: ten percent more people turning up means about ten percent more sales, as long as the extra people are as likely to buy. He finds it the easier of the two to get.

## Ask first

1. When are you closed for calls, and how far out is your next open slot?
2. How long is it from form submitted to first call or text? Measured, not guessed.
3. What does a person receive between booking and the call? List every touch.
4. What do reps do when they are not on a call? Is it written down?
5. How are leads handed out today, and does your best closer ever run short of good ones?
6. What was last month's show rate?

If there are no leads yet, this part can wait. Send them to `hormozi-leads`.

## Open more slots, sooner

Work through these in order. Each one makes booking easier for the buyer.

1. **Sell in the evenings and on weekends.** Buyers with jobs are free then. Few slots still fill, but at times that only half suit people, so more of them miss the call. A closed weekend also hurts Monday: weekend sign-ups pile into Monday, and many do not show.
2. **Offer only same-day and next-day slots.** The longer the wait, the fewer turn up. If the team cannot fit everyone, the fix is another seller, not slots further out.
3. **Let calls start on quarter hours.** A buyer who can pick 2:15 books more readily than one who must wait for 3:00. The booking tool blocks out the call length after the start.
4. **Put a "call us now" option beside the calendar.** A person who phones has the strongest intent there is. If leads need screening, show the number only after the screening questions.
5. **Never hide open slots to look busy.** It is a false signal, and it only makes booking harder.

His claim that the number of open slots predicts sales better than anything else comes from data at a scheduling software company he owns. Treat it as a direction to test, not a fact.

**When to loosen this.** It is built for consumer sales. Business buyers mostly want working hours, and a sale with several deciders may need a week to get everyone in the room. Then book the date that works for all of them and use the show-up steps below. A one-person business with no money for another seller picks two or three evening or weekend slots it can really keep, and lets the booking window stretch by a day or two when full.

**How this fits the earlier teaching.** "How many calls the team needs" in `parts/sales-team.md` says to sell on five or six days. His later teaching says seven days plus evenings. Use five or six as the floor for a small team, and move to seven once there are enough sellers to cover it without anyone working every day.

## Answer a new lead in under a minute

Interest is strongest in the first moments after someone asks. So the target for first contact is under a minute, not "the same day".

His reasons, which are his view:

- Many buyers go with whoever answers first, not whoever is best.
- Buyers judge how well the whole business is run from how fast it answers.
- "The leads got worse" is often "we worked the leads slowly". Check speed before blaming the ads.
- The first follow-up matters more than any later one.

**Decision rule for the owner.** Hold this up against everything else on the to-do list. If nothing else could lift sales as much, as fast, do this first.

**Set it up:**

1. Measure the current gap from form to first contact.
2. Send an instant alert to whoever is free.
3. Keep a rota so someone is always on during open hours.
4. Call twice in a row. The first call is often screened.
5. Add the "call us now" option from the section above.
6. Outside allowed calling hours, do not phone. Send an automatic reply that is openly automatic, and call when hours open.

**Working alone?** Nobody can answer in a minute while on a job. Set an automatic text that says when you will call, then call in the first gap. Example: "This is an automatic reply from Reed Plumbing. I'm on a job until 2 and will call you then."

He quotes study figures for how much speed helps. They are not verified here. Teach the direction and measure the user's own before and after.

## The off-call list

A written checklist for the time between calls, worked top to bottom, started again each time a call ends.

1. **Follow up** with open prospects.
2. **Confirm** upcoming calls.
3. **Pull appointments forward.** If a slot is truly open today, phone someone booked for a later day and offer it. A same-day call shows up far more often than one three days out. Even if they cannot move, they have now spoken to a person and been qualified, and if they do move, the later slot is free for someone else.
4. **Release unconfirmed slots.** A few hours before, offer anyone who has not confirmed the same time tomorrow, and refill today's slot. ("Show-up steps" below gives the other choice, keeping the slot. Which to use when is in "Book, pull forward, confirm or release" in `parts/pipeline-and-follow-up.md`.)
5. **Phone each new booking the moment it arrives.** Qualify them (check they have the problem and can reasonably pay). If they are free, run the call now.
6. **Prepare.** About five minutes per appointment: look up the person or business and read the notes. The rule is that a buyer never has to repeat themselves. A seller who repeats the buyer's own words back earns trust.

Two standing rules go with the list:

- **Next contact in both calendars.** No call ends without the next step booked in the buyer's diary and the rep's.
- **The short list.** Each rep keeps a visible list of their few most valuable prospects and touches it daily.

His later version for closers who work a pipeline (notes, list order, end of day, a follow-up sequence) is in `parts/pipeline-and-follow-up.md`.

A rep's first job is getting more chances to sell. A rep who works this list has a fuller day than one who waits for the calendar.

## Show-up steps

No single trick gets people to turn up. Show rate rises a few points at a time from a list of small steps. Have the user list every touch between booking and call, add two steps, measure for two weeks, then add more.

Steps to choose from:

- A reply within minutes of the booking.
- Something useful sent ahead.
- A short personal video or voice note from the person they will meet.
- An introduction message where the booker presents the closer by name.
- A small gift for attending.
- A question left open between booking and meeting.
- Prepared work that is shown live on the call, such as a custom plan explained in the meeting, not emailed ahead.

**A small choice before the call.** Ask a small preference question tied to something real: which welcome gift, which size, which topic to cover first. A person who has made a choice feels expected and is more likely to come. Example: a dance studio texts, "I've set aside a starter pack for you. Do you want the morning or evening class list in it?"

**Three personal touches.** Layer three messages from a real person on top of the automated reminders: about a day before, the morning of, and an hour before. The day-before one should show that someone prepared for them, so the buyer knows a person is expecting them. Do the work before saying it is done. Example for a business service: "We went through your site and found three things we can fix quickly. I'll walk you through them tomorrow." Send personal touches from a real phone as a voice note or short video. Let automated messages look automated. Do not dress a robot up as a human. While the team is small, the owner does this by hand.

**Reward show rate.** Each week, name the rep with the best show rate and ask them in front of the team what they did. A small flat prize is optional. Setters (people who book the calls) should be paid on bookings that show, not on bookings made. (His later teaching pays them on closed sales. When to use which is in "Pay on closed sales" in `parts/sales-pay.md`.)

**When nobody answers the reminders.** Keep the slot, and book a second person into it. Have a plan for the day both turn up, such as a second rep on standby, so nobody is left waiting. A solo seller should not double-book. Release the slot instead.

**Then ask the bigger question.** Why do so few people trust us enough to turn up? A stronger reputation and better-chosen prospects fix more than any reminder.

His before-and-after show rates and the lift he credits to prep work are his history.

## Best leads to best closers

Sharing leads out evenly feels fair and wastes the best ones. His rule: the strongest leads go to the strongest closers, and the weakest go to the newest reps.

1. **Score leads from your own data.** Find the two or three traits that most often come before a sale. Grade each lead on them, for example green, yellow, red.
2. **Route by grade.** Green leads to the top closers, along with the best time slots. Red leads to new reps.
3. **Publish the rule** and the path to earning better leads, and apply it the same way to everyone. Otherwise it looks like favouritism.

What it does: the leads that cost most meet the person most likely to close them. New reps learn on the leads that cost least to lose. A visible top earner draws ambitious recruits, but tell recruits what a typical rep earns too.

**For the new rep.** Weak leads are good practice. They are still people, so nobody is pushed into a purchase that does not suit them or that they cannot afford. Treat an unlikely buyer exactly like a likely one: either they buy, or you got a full run-through. Going through the motions builds bad habits. His advice to a new seller is to ask for the low-graded leads nobody wants.

**Floor rule.** His rule bans complaining about leads or pay in front of the team. Do not copy the pay half: in many places, the US included, most staff have a legal right to discuss pay and working conditions with each other. Set it as a routine instead. If lead quality has truly shifted, the rep tells the manager privately, with the numbers, and keeps working leads the same way.

**Fair comparison.** Once leads are routed by grade, closing rates across reps no longer compare like with like. Judge each rep against others working the same grade. See "Low performers" in `parts/sales-team.md`.

His stories of one rep's income and one company's lift from routing are single examples.

## Ask for a referral on every call

Reps can make their own leads by asking everyone they speak to, buyers and non-buyers alike.

- **Ask for a name, not a yes or no.** "Who do you know who is dealing with the same thing?" works better than "Do you know anyone?"
- **A sincere compliment helps**, if it is true: "You've clearly thought this through. Who else in your circle is working on it?"
- **If the answer is "nobody",** ask gently whether something about the offer makes them unsure about passing it on. That often surfaces a doubt worth hearing.
- **Make it a script step** so it happens every time.
- **A name is not permission.** The person named has not asked to hear from you. Have the buyer make the introduction, or check contact rules first. In health, legal, or money services, asking for names can also break privacy or referral rules.

Referred people tend to buy more easily, so a name from every few calls adds up. His figures for how often people give a name are his claims. He also uses a teasing line that makes the buyer feel guilty for holding back. Leave that out. The plain question is enough. More ways to ask are in "Seven ways to ask" in `hormozi-scale`.

## Fixed material before the call

A buyer needs a certain amount of information before they can decide. Picture a runway. Where the runway sits matters little: a long first call then a short close, a webinar then a call, a video then a call.

- **Put what never changes into fixed material:** a recorded walkthrough or sales video seen before the call. The closer then spends the call on this buyer's decision. Reps who recite the same explanation all day go flat and stop listening.
- **Use it to qualify and book, not to close a costly offer.** For a large purchase a person should still take the order. His cut-off for "too costly for a checkout page" is his view.
- **Do not rebuild a process that already works.** If enough people are getting through, swapping a webinar for a call, or the reverse, changes the shape and not the result.

The fixed material must make the same true claims the rep would make live.

## What to hand back

1. Calendar changes: new open hours, the booking window, quarter-hour starts, a "call now" option.
2. The measured time to first contact today, the target, and who answers when.
3. A written off-call list for the user's team, in order.
4. The show-up touches in place now, the two to add, and the date to re-measure.
5. A lead score with two or three traits, the routing rule, and the published path to better leads.
6. The referral question, in the user's own words, placed in the script.
7. A list of what needs a legal check: contact rules, staff hours, pay and prize terms.

## Mistakes to call out

- Closed evenings and weekends, then a Monday full of no-shows.
- Booking people a week out.
- Hiding open slots to look in demand.
- "We call everyone back by end of day."
- Blaming lead quality before measuring speed of first contact.
- Reps idle between calls with no written list.
- Saying a slot "just opened up" when it did not.
- Promising prep work or a gift and not delivering it.
- Automated messages dressed up as personal ones.
- Tracking closing rate and ignoring show rate.
- Splitting leads evenly, or routing them by a rule nobody can see.
- Lead complaints that go round the team and never reach the manager with numbers.
- Never asking for a referral, or asking with a yes-or-no question.
- Rebuilding a working process just to change its shape.

## Guardrails

- **Scarcity and timing claims must be true.** Only say a slot opened if it is open. Do not invent a cancellation or fake a full calendar.
- **Gifts and prep work.** Offer only what will be delivered, and do the prep before saying it was done. If a gift has conditions, say them.
- **Contacting leads** by call, text, or voice note is covered by consent, do-not-call, and calling-hours rules that differ by place. Check before setting up instant calls and repeat reminders.
- **Evening and weekend selling** is covered by working-hours and overtime rules. Build the rota within them.
- **Lead routing, pay on shows, and prizes** can raise fairness, wage, and tax questions. Put the rules in writing, apply them evenly, and have them checked. Never route by a trait the law protects.
- **Never sell to someone who cannot benefit.** A lead score ranks likelihood to buy. It does not make a poor fit a good one.
- **Referrals.** Ask plainly, with no guilt. Any reward for a referral must be true, clear, and allowed for the user's kind of business.
- **His numbers are his history.** Show rates, lifts from extra days, response-time statistics, and income stories are examples only, and several come from his own software company or are unverified.
- This is not legal, tax, or financial advice.

---

# FILE: parts/call-setup-and-opening.md

# Call Setup and Opening: before the call and its first minute

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on preparing for, booking, and opening sales conversations (logged in SOURCES.md).

This part covers what happens before the questions start: what to say when calling a new lead, who gets a call, what they see beforehand, how the booker hands over, how the first seconds go, and who should be taking the calls. It also covers making an offer at your own event. The body of the call is in `parts/sales-call.md`. How fast to call a new lead, and show-up steps, are in `parts/between-calls.md`. Roles and hiring are in `parts/sales-team-system.md`.

## Ask first

1. How long is it today between a lead filling in a form and a person contacting them?
2. Who books the call and who takes it? What does the booker say about the closer?
3. What does a lead see or receive between booking and the call?
4. How do your calls open? Ask for the first thirty seconds, word for word.
5. How many sales calls a week are there, and how full is the owner's calendar?

## Phone opener for a local lead

For calling someone who has just filled in a form for a local business. Call straight after the form comes in (see "Answer a new lead in under a minute" in `parts/between-calls.md`). Short beats, with a pause after each:

1. Their first name, as a question. Wait.
2. Your first name. Wait.
3. The business name, and where they signed up.
4. A light remark that you are a real place nearby. Name the cross streets or a landmark.
5. Ask what time they want to come by. Offer to text the address.

An online business has no street corner. Swap step 4 for one true detail from their form, and step 5 for a call or demo time.

Example: "Sam? ... It's Jo. ... From Oak Street Studio. You just filled in our form. We're real, I promise. Corner of Oak and Third, by the bakery. What time suits you today?"

**"I'll come back later" is not a sale.** People rarely return. Do not accept it as a result. Ask what would need to be true for them to go ahead, and agree a set time if they need one. Ask once. If they still want to wait, let them, and do not treat it as a dodge. Payment problems are in "Taking payment at the close" in `parts/trust-and-payment.md`.

## Free sales call, qualified on ability to pay

His earlier habit, and many advisers' habit, is a paid first consultation at so much an hour. His later view: that caps income and attracts people who want an hour, not a result.

- **Replace it with a free call that is openly a sales call** for a fixed-fee service. Say so in the booking text.
- **Qualify before the call on four checks:** budget, who else decides, how much it matters, and how soon.
- **Question shapes for the form:** "Can you invest [price] to get [result]?" "Is anyone else involved in deciding?" "What happens if this isn't solved?" "When do you want to start?" with a drop-down, and the nearest dates called first. Add one or two must-haves taken from your longest-staying customers, stated as facts ("has at least one employee"). People who fail are declined or sent to a lighter option. Screening costs some leads and makes the firm look selective.
- **Qualify on ability to pay, not on how impressive the person looks.** Do not turn someone away because their plans seem unlikely. Do turn them away if the service cannot help them, or if paying would mean money they do not have.
- **Send a five to seven minute video first:** how you work, who you have helped, typical results, what the call is for. It sells the main service only. Leave the cheaper option out of it.

**When a paid first visit still fits.** Where the first visit delivers real work, a small fee can lift show rates. Where the advice is the product, as with many lawyers, accountants, and clinicians, a paid consultation is normal, and the rules of the field may limit a free sales call. Check them. See "Sell at the moment of greatest need" in `parts/diagnostic-sale.md`.

Example: an adviser to musicians stops charging for the first hour and takes calls only from people who confirm a budget on the form.

## Getting the pre-call video watched

Why to move the repeated part of the pitch into a recording is in "Fixed material before the call" in `parts/between-calls.md`. Two details for the seller:

- **Say it at booking.** The booker says the first question on the call will be whether they watched it, and that if not, the closer will wait while they do. The closer then does exactly that, and says it saves a ten-minute lecture. The live call starts at "how did that sound?"
- **Send a second, different video after booking:** how to prepare, and answers to the worries people usually raise early.

Page layout for the video belongs to `hormozi-leads`.

## Prepare, and show it in the first minute

- **How long.** For a call you run every day, spend about a tenth of its length preparing: five or six minutes for an hour. For a rare, high-stakes meeting, flip it and spend hours per hour.
- **Checklist.** Who will be there, their background, the agenda, the problem to solve. Look at the person's profile. Look at their company from the outside, the way a stranger would. Staff serving an existing customer read the last call notes and the sales notes.
- **Show it early.** Mention one specific thing you learned in the first minute. It tells the buyer this person did the work.
- **Take notes and read them back.** Write down personal and business facts. On a second call, open by reading back their details. That answers "will this work for my situation?" before they ask. Buyers judge the product by the sales process, so a question asked twice reads as a disorganised company. Ask the user: "Where do first-call notes live, and what does the buyer get asked twice?" Example: "You said mornings were the only time that worked last time. Ours run at 6 and 7."
- **Newcomers win on preparation.** Known names win on reputation. A new seller can arrive with a problem already spotted and a suggested fix.
- Better five minutes late and prepared than on time and blind. Tell them you are running late.

## The booker's hand-off

The sale starts at the click, not at the call. The ad, the booking call, and the booker's script all move the close rate.

- **Build the closer up, truthfully.** Name them. Say how many people like this lead they have helped. Give one or two quick wins that match what the lead just said they want. Then offer a specific slot. Compare that with "someone from our team will reach out".
- The closer must then live up to the picture.
- **Teach with a question.** "Did you find us through the city's best-of list?" Even on a no, the lead now knows the fact. An award or a listing brings no business by itself. Telling leads about it does.
- **Pass the notes on.** See "R: Reinforce the decision" in `parts/sales-call.md`.

**Left out on purpose.** He says he once played both booker and closer under two names and now calls that deceptive. Do not coach it. Offer only slots that exist.

## Open with promise, proof, plan

The first fifteen to twenty seconds set the agenda in three beats:

1. **Promise.** What they came for.
2. **Proof.** That you have done it for people like them. Must be true.
3. **Plan.** How the call will run, that at the end both sides decide if it fits, and that if it does not, they still leave with something useful.

Example: "You booked because you want your weekends back from the books. We've done that for about two hundred trades firms. I'll ask some questions, show you how it would work, and we'll decide together if it fits. If not, you'll still leave with two fixes."

**No customers yet?** Leave out borrowed or inflated proof. Say what is true: that you are new, what relevant work you have done, or what you noticed in preparing. Whatever they are told they will leave with, give it, sale or no sale.

Then go straight to why they took the step they took. See "C: Clarify why they are here" in `parts/sales-call.md`.

**Agenda first or care first?** "Anxious buyers" in `parts/sales-call.md` says to spend the opening just caring. Both stand. Use the agenda opener with busy business buyers, who like skipping small talk and want to see a professional. Use the caring opening with wary or worried consumers. If unsure, give the three beats in one warm sentence and then ask about them.

## Open from the chooser's seat

For a programme that truly turns some people away. Replace small-talk openers with this order:

1. Your name and one line of background that bears on their problem.
2. A link to what they just saw: the presenter, the video, the ad.
3. "What stood out most for you?" This brings back the mood they were in when they booked.
4. Frame the call as checking whether they meet the conditions for the programme, the guarantee, or the start date. Name the conditions. These are the normal qualifying points (need, budget, decision-maker, timing) stated as entry criteria.
5. Say what happens if they fit, and where you will point them if they do not.

Example: "Before anything else, there are three things I need to check to see if our guarantee can apply to you."

Only use it where the conditions are real. If everyone "qualifies", the frame is a pressure trick.

## The owner sells until the calendar is full

With few leads, the owner should take every sales call until they run out of time. Ask: "How many calls a week do you get, and who takes them?" If the calendar is not full and the answer is "a rep", suggest the owner takes them back for now.

Why:

- The owner hears first-hand whether a no is about price, wording, or the wrong buyer.
- It removes "is the rep any good?" as an unknown while the offer is still being tuned.
- The owner's belief usually closes more. (The close rates he suggests are guesses.)
- It saves commission while money is tight.

A plain opening for these calls: who you are, why you are calling, that the call is recorded, a short hello, then the agenda. For example: go through the free tool they asked for, learn their numbers, and if it fits, explain how you help.

When the calendar is full, go to "Before the first hire" in `parts/sales-hiring-and-training.md`.

## Selling at your own event

For an offer made at an event the user hosts. The pitch itself is in "Full pitch or no pitch" in `parts/objections-and-closes.md`.

- **Tell people beforehand** that an offer will be made. An event sold as pure teaching that turns into a pitch burns trust.
- **Only the host sells.** Guest speakers do not pitch.
- **Keep it short.** The room already likes the host. His ran about a quarter of an hour.
- **Place it just before a break,** so staff can sign people up while interest is fresh.
- **Judge it against the qualified people in the room, not the head count.** If attendees can be sorted by size or income, measure the close rate on the ones the offer fits. Example: 120 attend, 40 fit the offer, 18 buy. The true rate is 45%, not 15%.
- A room made only of qualified buyers can close far higher than a mixed one. His figure for that is his example only.

## What to hand back

1. A phone opener for new leads, in their voice.
2. The four qualifying checks, and the booking text that says the call is a sales call.
3. An outline for the pre-call video, and the line the booker uses to get it watched.
4. A prep checklist and the one specific thing to mention in the first minute.
5. The booker's hand-off line, with only true facts about the closer.
6. An opening for the call: promise, proof, plan, or the caring version, with which buyers get which.

## Mistakes to call out

- Opening with "so, what are we doing today?"
- "Someone from the team will be in touch."
- Qualifying on how impressive a person seems instead of whether they can pay.
- Charging by the hour for a first chat when the real product is a fixed-fee service.
- Sending a pre-call video and never checking it was watched.
- Hiring a closer while the owner's calendar still has room.
- Entry conditions that nobody ever fails.
- Counting event sales against everyone in the room.
- Letting guest speakers pitch.

## Guardrails

- **Everything said about the closer, the proof, awards, and results must be true.** No invented names, roles, or slots.
- **Say what the call is.** If it is a sales conversation, the booking text says so. "Free" must be free.
- **Entry conditions must be real.** Use them only if some people are truly turned away.
- **Calling and texting leads** is covered by consent, hours, and do-not-call rules that differ by place. Call only people who asked to be contacted, and check local law.
- **Recording.** Tell people the call is recorded. Many places require consent.
- **Event sales.** Sales made away from your normal place of business, such as in a hired room, often carry a legal right to cancel, and written notice of it. Check local law. Nobody is kept in the room or rushed at the break.
- **Customer details in notes.** Keep only what serves the sale or the service, and follow local privacy rules.
- **Booking fees and cards** taken ahead need the fee stated clearly and a clear OK for the charge.
- **His numbers are his history.** Examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/diagnostic-sale.md

# The Diagnostic Sale: one standard service, sold as a personal plan

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on selling plans in service businesses (logged in SOURCES.md).

This part is for businesses that sell visits, sessions, or jobs one at a time and want buyers to commit to a whole plan. The buyer measures where they are, picks where they want to be, and the distance between the two sets the size of the job. Delivery does not change. Only the presentation does. The general call structure is in `parts/sales-call.md`. Recommending a set of items is "Prescribe, don't list" in `parts/trust-and-payment.md`.

**Honest versions only.** In his version the buyer's card is saved before anything is sold, described as routine set-up, so the close is only "shall I use the card on file?". That works by lowering the buyer's guard. Here a card is taken early only for a real reason that is said out loud, and nothing is charged without a clear yes to that amount.

## Ask first

1. What do you sell today, and in what unit? (A visit, an hour, a month, a job.)
2. How many first-time buyers come back, and how many buy a plan or package?
3. What result is the buyer really after, and how could they measure it themselves?
4. At what honest pace do your customers usually make progress?
5. In what order does a first visit run today: assess, deliver, then offer the plan? Or another order?

**When it does not fit.** Skip this for a true one-off (a single repair, a simple product), where one visit is all the buyer needs. For a large sale with several approvers, the gap sum still helps, but the decision will not happen in one meeting.

## The diagnostic sale

Keep one standard product so delivery stays simple. Present it as the route from where this buyer is to where they want to be. Seven steps, in order:

1. **A short form before the meeting.** Four questions: what brought them in, how long it has been a problem, what it has cost them, and where it goes if nothing changes.
2. **Current state.** The buyer places themselves on a neutral measure: a scale, a rating, a chart they point at, a checklist. The measure gives the hard news, not the seller.
3. **Desired state.** The buyer picks where they want to be.
4. **Obstacle.** Ask what has stopped them so far. Write down their exact words and use them later.
5. **Price the gap.** Explain the few things someone in their position needs. Then do the sum out loud: the gap, divided by a realistic pace, gives a length or a quantity, and that gives the price.
6. **A conditional guarantee tied to the goal.** Conditional means it applies if the buyer does the agreed steps. Get a clear yes to those steps. Guarantee design is in `hormozi-offers`.
7. **A true reason to prepay,** such as a real saving for paying up front.

Because the buyer set both ends, the size of the job came from them, and so did the price. "Too expensive" turns into a talk about their own goal.

Example: a reading tutor tests the child's level with a standard test. The parent picks the target level. At the usual pace the gap is 30 weekly sessions, so the plan is 30 sessions, not "let's try a few and see".

**Three kinds of sale.** Quick transactional sales, tailored consultative ones, and enterprise sales with many approvers. A simple business does best keeping one standard thing to deliver and borrowing only the tailored feel. Do not start building custom work for each buyer.

## Price by the goal, not by the package length

His later teaching replaces 3, 6, and 12 month packages with a weekly price and a length set by the goal. When buyers choose from a list of lengths, most pick the shortest.

1. Ask where they are and where they want to be.
2. State a comfortable, honest pace of progress.
3. Work out the weeks. Add any wind-down or upkeep phase the result needs.
4. Multiply by the weekly rate. Say the total.
5. Pair it with a conditional guarantee, if you can afford one: if they do the agreed actions for the whole period and are not there, you keep working with them at no charge until they are. Write the terms down. A small business that could not carry open-ended free work sets a clear limit, such as a number of extra weeks. In health and other regulated fields, guaranteeing a result may be banned.
6. Say what happens if they stop early: what is refunded, what is owed. Put it in writing.
7. When the plan ends, offer a membership at a similar payment so they keep the result.

His answer for a business that wants longer commitments is a longer upkeep phase. Do that only when the result really needs the upkeep. Stretching it to suit the business is padding.

Example: a language school charges by the week. Reaching conversational level at the usual pace takes 30 weeks, so the plan is 30 weeks plus 8 weeks of practice groups.

**When to keep fixed packages.** Fixed lengths still suit work where the result cannot be measured by the buyer, or where every buyer truly needs the same amount. Package and price design is in `hormozi-offers` and `hormozi-money`.

**Rolling into a membership.** He has payments carry on automatically when the plan ends. Do that only if the buyer was told and agreed at the sale: the price, the date it starts, and how to cancel. It must never be a surprise.

## Fitting it to any trade

When the user says "this wouldn't work in my industry", ask three things:

1. What is "current" for your buyer, and how could they measure it themselves?
2. What is "desired"?
3. How can the distance between them be broken into a time or a quantity that ties to a price?

Then sell the finished picture as one plan, not one visit at a time. People buy the picture in their head, not the service list.

- A painter sells a weatherproofed house by a finish date (the coats, the days, a make-good if the date slips) instead of an hourly rate.
- A clinic has the buyer point to where they are and where they want to be on a chart, then sets out the whole series of visits.
- A bookkeeper scores the buyer's records against a checklist, the owner picks "ready for the bank by June", and the plan is the months of clean-up that takes.

## Sell at the moment of greatest need

A hungry person asked if they want two steaks says yes. Asked after a great meal, they say no, though they loved it. Many service businesses relieve the problem first, send the customer home feeling better, and plan to present the full plan next visit. Many never return, or no longer feel the need.

Keep the same steps and change the order:

1. **Assess first.** Make the gap between where they are and where they want to be visible. A gym runs a simple strength test. A web studio runs a speed test on the buyer's site.
2. **Present the plan and ask for the decision.**
3. **Then deliver the first session.**

Remove whatever forces a second visit. Collect details on the booking call. Prepare the paperwork and the plan template before they arrive. That way they can decide on the day if they want to. If they want to take the written plan home, give it to them and book a time to talk.

**A small paid first visit** can lift the show rate, because people who have paid a little tend to turn up. His fee was small and is only his example. Say the fee clearly when booking, and take the card with their clear OK. If the fee stops people booking, go back to free and still collect the details ahead. (For a free call that is openly a sales call, see "Free sales call, qualified on ability to pay" in `parts/call-setup-and-opening.md`.)

**Never hold back needed care or work to make a sale.** In health settings the order of care is a professional and legal matter, and the professional decides it, not the sales process.

**Check what staff really do.** Before changing the script or buying more ads, have someone go through the sale as a customer and see whether the form, the two states, and the plan offer happen at all. The routine and the rollout are in "Installing a new sales process" in `parts/sales-management.md`. Example: a clinic owner finds staff sell single visits and never ask for a goal. The fix is a goal chart and a plan, not more ads.

## What to hand back

1. The four pre-sale form questions, worded for their buyer.
2. The measure the buyer will use for current and desired state.
3. The gap sum: unit, honest pace, weeks or quantity, weekly rate, total. Use their real numbers.
4. The conditional guarantee in one plain sentence, with the buyer's side of the deal, and a note to have the terms checked.
5. The first-visit order: assess, present, deliver, with what gets collected before they arrive.

## Mistakes to call out

- Quoting a per-visit or monthly price before the buyer has named a goal.
- The seller announcing the bad news instead of letting the measure show it.
- A pace padded to make the plan longer.
- Offering three package lengths and watching everyone pick the shortest.
- Delivering the relief first and presenting the plan "next time".
- Saving a card as "set-up" without saying why.
- Customising delivery for each buyer when only the presentation needed to change.
- Rolling out a new process and never checking what staff actually say.

## Guardrails

- **Prescribe only what the buyer needs** to reach the goal they stated. The pace must be one you can honestly deliver. Padding the plan is overcharging.
- **Card details and charges.** Take a card early only for a real, stated reason. Each charge needs a clear yes to that amount. Take details through your payment system only.
- **Renewals and memberships.** Any payment that continues after the plan must be disclosed and agreed at the sale, with an easy way to cancel. Auto-renewal rules differ by place. Check local law.
- **Guarantees** must be written clearly, including what the buyer must do, and honored without argument. Never promise a result that depends on the buyer's effort without stating that condition.
- **Prepay savings and deadlines** must be real. Money taken ahead for work not yet done is regulated in some fields and places, and must be refundable on the terms stated.
- **Buyers in pain or distress,** or paying for a child, are easy to oversell. State the smallest plan that would do the job, and never push anyone toward debt.
- **Health, medical, and similar settings.** This part gives no health advice. What care a person needs, and in what order, is for the licensed professional and the law to decide.
- **His numbers are his history.** Results he quotes come from particular businesses. Examples only. One of his worked sums contains an arithmetic slip, so use the method and the user's own numbers.
- This is not legal, tax, medical, or financial advice.

---

# FILE: parts/discovery-pitch-and-voice.md

# Discovery, Pitch, and Voice: the middle of the call, done precisely

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on discovery questions, the pitch, saying the price, and tone (logged in SOURCES.md).

This part sharpens three moments inside the call in `parts/sales-call.md`: getting the buyer to name real problems, pitching only against those problems, and how the words are spoken. It comes from his 2025 and 2026 lessons. Use it when the outline is in place and the call still falls flat.

**Honest versions only.** Silence after the ask is there to give the buyer room, not to make them squirm. A problem is only labelled as one you solve if that is true. Call a price high only when it is. A clear no ends the pitch.

## Ask first

1. Of your last ten sales, how many said yes the first time you asked?
2. In discovery, what does a typical buyer say their problem is, word for word?
3. How many features or parts of the offer do you mention in the pitch?
4. What happens in your voice and pace when you reach the price? Is there a recording?
5. Does every seller say the same words, or does each have their own version?

## Where to look when the close rate is low

Sellers tend to fix objection answers first. By his teams' own figures, only a minority of sales are saved after the first no. Most of the selling is done before the ask, and a good part of it before the call, by what the buyer saw first.

Check in this order:

1. What the buyer sees before the call. See `parts/pre-call-video-and-quoting.md`.
2. Discovery. See "The dig-deeper loop" below.
3. The pitch. See "Pitch in threes".
4. Only then, objection answers. See `parts/objection-model.md`.

If nearly every sale said yes at the first ask, there are two possible readings: the work before the ask decides most calls, or hesitant buyers are being lost with no good answer. Sales alone cannot tell you which. Listen to five lost calls. If the buyer never named a clear problem, fix discovery. If they did, and one concern stopped them, fix that answer. The share he quotes for sales won after a first no is his teams' history, so have the user count their own.

## The dig-deeper loop

Discovery has one job: the buyer says, in their own words, problems that match what is sold. Most lost calls are lost here.

When answers are thin or one word, switch between two prompts until something concrete lands:

- "Can you give me an example?"
- "Can you be more specific?"

Example: "work is patchy" becomes "we quoted eleven jobs last month and won two".

Then:

1. Say the concrete thing back and get a yes.
2. Give it a plain category name that you sell against, and check it. "That sounds like a follow-up problem. Fair?"
3. Ask what else is holding them back. Repeat until there are two or three named problems.
4. Read the list back, get agreement, and ask: "If those were fixed, would you get where you want to go?"
5. Ask permission to explain how you would help.

For a buyer who is guarded or hostile, not just brief, use "When the call is going badly" in `parts/sales-call.md`.

The label must fit what they said. Do not steer every answer toward a problem you happen to sell. If their real problem is not one you fix, say so.

## Pitch in threes

A tighter form of "S: Sell the vacation" in `parts/sales-call.md`. That section builds the pitch on three fixed pillars. This one builds it on the two or three problems this buyer just named. Use pillars when buyers all arrive with the same problem. Use the buyer's own list when discovery produced a clear one.

1. Bridge with permission: say you think you can help and ask if they want to hear how.
2. For each named problem, four beats: the problem, your answer to it, what that gives them, and a check ("would that help?"). Add one piece of proof for that part if you have it.
3. After the last check, ask for the sale.

**Mention only what maps to something the buyer said.** Each extra feature is one more thing to disagree with. It is an objection the seller created by talking.

Example for a payroll service: "You said Fridays go on fixing timesheets. We collect them by text on Thursday, so Friday is clear. Would that help?"

## Saying the price

For a seller who freezes, rushes, or discounts before anyone asks.

- **If the buyer already knows the range** (his preference, from the pre-call material), just ask whether they are ready to start.
- **If not, warn first.** Say calmly that it is not cheap, pause, give the number, ask "does that work for you?" and stop. A buyer on a tight budget is braced, so there is no shock. A buyer with money pictures something bigger, and the real figure lands under it. The pause lets a nervous seller breathe out.
- **In person,** write the figure down and turn the paper or calculator toward the buyer.
- **Then go quiet.** After the ask comes the longest silence of the call. People need time to decide, and their own reasons count for more with them than the seller's. A seller who keeps talking interrupts that, and often starts discounting.

Example: "Fair warning before the number: this isn't the cheap option. ... It's four thousand for the season. Does that work for you?"

If the buyer says they cannot afford it, believe them. Go to "When to stop" in `parts/objections-and-closes.md`. Do not wait them out.

Pair the number with the return it buys. See "Frame the price as a return" in `parts/trust-and-payment.md`. Wording choices for the question itself are in "How to word the closing question" in `parts/objections-and-closes.md`.

Use the warning only when the price really is high next to the alternatives. Never hint at a bigger made-up figure to make the real one look small. He quotes a figure for how much a few seconds of silence lifts sales and could not name the source, so do not repeat it.

## The analogy bank

A comparison borrows what the buyer already knows about a familiar thing, so it says more in fewer words than an explanation. "Step 3" in `parts/sales-call.md` says to keep short comparisons ready. This is how to build the set: one picture for each doubt buyers commonly hold.

| The doubt | What the picture must show | An example |
|---|---|---|
| "Can I buy just one piece?" | Every part is needed | A bike with one wheel is not half a bike. |
| "Why isn't it working already?" | One weak spot limits the rest | A hose with a kink: more water pressure does nothing. |
| "Why does it take months?" | It builds in layers | Bread has to rise. A hotter oven only burns it. |
| "Why not the cheapest?" | Cheap is risky for one-shot choices that are hard to undo | Nobody shops for the cheapest brake repair. |
| "I'll start later." | Waiting does not make it easier | The queue does not get shorter while you stand looking at it. |
| "Will it work for me?" | Following the method gives the result | Follow the knitting pattern and you get the jumper. |
| "Is yours the only way?" | Several routes reach one place | Three roads go to the same town. Ours is the paved one. |

Opposite points have opposite pictures, so choose by what this buyer doubts. Help the user write five or six for their own product, in their own words.

A picture must fit the truth of the product. Do not use a "follow it and it works" picture where the result depends heavily on the buyer's effort or on things nobody controls.

## Five voice controls

"Sound confident" cannot be acted on. Five things a voice does can be. "Tone and conviction" in `parts/sales-call.md` says belief fixes tone faster than drills. Both hold: belief is the cause, and this is the mechanical half that can be coached from a recording.

**Three stay constant, so the buyer can follow:**

1. **Volume.** Loud enough to hear. It matters most in person.
2. **Speed.** Slow enough to follow, not so slow it drags. Too fast lowers trust, and fast plus loud feels aggressive.
3. **Clarity.** Every word said fully.

**Two change on purpose:**

4. **Pauses.** A short pause puts weight on the words just before it. A long one hands the turn to the buyer.
5. **Pitch.** A voice that rises at the end asks for a reply. A flat or falling one does not.

- **Fix for a fast talker:** ask them to pronounce each word fully. The pace drops without them thinking about pace.
- **Nerves peak at the price and the concerns after it,** so that is where speed creeps up. Ask the user: "Record one call. Which of the five slips when you reach the price?"
- **Words first, then tone.** A seller sounds scripted because they are still reading. Once the words are known cold, attention is free to listen, and the rhythm sounds natural. If each seller says different words, nothing can be compared or coached. The team side of this is in "1. The script" in `parts/sales-team.md`.

What a rising or falling voice signals differs by language and accent. Use what sounds natural to the user's buyers.

His pace range in words per minute is his example, not a standard.

## Three marks on the script

Only the two changing controls need writing down. Three marks cover them:

- **Three dots** mean a short pause.
- **A full stop** means stop and wait.
- **A question mark** means the voice goes up.

The seller reads the line the way its punctuation says, so every seller delivers it the same way. In one lesson he splits the pause into three lengths: short, medium (a "make sense?" that draws a reply), and long (wait until they speak). Use the simpler set unless the team needs more.

The closing question uses both changing controls: the voice rises into the question, then the long pause. Example, marked up: "So that covers Fridays... and the audit. Would you like to start this week?" Then nothing until they speak.

A side benefit of a steady pace: call lengths become steady too, and a pitch can be timed by its word count.

## What to hand back

1. The order to look in for this user's low close rate, with their own count of first-ask yeses.
2. The two dig-deeper prompts and the category names their buyers' problems fall under.
3. A pitch built from one real buyer's two or three named problems, four beats each.
4. Their price line, with the warning only if it is true, and the silence written in.
5. Five or six comparisons, one per common doubt.
6. Their closing lines marked up with the three marks, and which of the five voice controls to work on first.

## Mistakes to call out

- Working on objection answers when most sales are decided before the ask.
- Accepting a vague answer in discovery and pitching against it.
- Labelling the buyer's problem as something you sell when it is not.
- Listing features the buyer never asked about.
- Talking after the ask.
- Calling the price expensive when it is not, or implying a higher figure that never existed.
- Coaching "be more confident" instead of naming which of the five controls slipped.
- Working on tone before every seller knows the same words.
- A comparison that promises more than the product does.

## Guardrails

- **True labels and true proof.** Problem names must match what the buyer said. Proof for each part must be real and typical, or labelled if not.
- **Price out loud, and true.** The buyer hears the real price before paying. No invented higher figures, and "expensive" only when it is.
- **Silence is room, not pressure.** If the buyer says no, or asks for time after an honest attempt, respect it. A clear no ends the pitch.
- **Not your problem to fix?** Say so and point them somewhere better.
- **Recording calls** for voice review may need the other person's consent. Check local law.
- **His numbers are his history.** Pace figures, rescue rates, and silence claims are examples or unsourced. Do not quote them as targets.
- This is not legal, tax, or financial advice.

---

# FILE: parts/objection-model.md

# The Objection Model: where the hesitation really comes from

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on closing and objections (logged in SOURCES.md).

This part is the fuller map behind `parts/objections-and-closes.md`. That part gives first answers for price, stall, and decision-maker. This part explains why buyers hesitate, adds the time and fit objections, and gives three honest closes that work on almost any concern. Use it when the user wants to understand the logic, or when the short answers have run out.

**Honest versions only.** Several lines he uses in these lessons work by pressure: joking that a partner must want the buyer to stay stuck, remarks about a buyer's body or what they spend money on, urging people to borrow or "find" money, and identity flattery used to corner someone. None of those are taught here. Every pattern below is a question the buyer is free to answer either way. Use them only when the product truly fits this buyer and they can afford it.

## Ask first

1. What exactly did the buyer say, word for word, and was it before or after you asked for the sale?
2. What did they say next, after you answered? (A second, different concern is a clue. See "The three layers".)
3. Does the offer have a guarantee, a trial, or a cancel window? Several of these patterns lean on one.
4. Did the buyer say out loud that they want the result, and that they think this could get them there?
5. Can this buyer honestly afford it? If not, stop here and go to "When to stop" in `parts/objections-and-closes.md`.

## The aim is a decision

The goal of a close is that the person decides. It is not that they buy. He counts three good endings: they buy and feel sure, they pass and feel sure, or someone who was stuck finally chooses.

- A seller who can honestly be glad about a clear "no" stops sounding needy. Buyers feel that and open up.
- He calls this logical selling. Feeling may get someone to act today. Sound reasons are what stop the refund request tomorrow. So each answer to a concern should leave the buyer with a reason they could repeat to a sceptical friend.
- **Selling is everything before the ask. Closing is everything after it.** Handle most concerns before asking.
- **Trust is a sliding scale.** Ask "how much do they trust me?" not "do they trust me?"
- **Tell new reps on day one to expect no.** Hearing it is the job.
- **Expect a no.** If the buyer could decide alone, they would have just paid. Helping with the hesitation is the job, not a failure.
- **Learn the logic, not the lines.** These are ways of thinking a concern through. A memorised line said to the wrong concern sounds like a trick.
- His rough picture, as an example only: out of 100 buyers, a few will never buy and a few will buy whatever you say. For the second group, take the payment and stop talking. The skill is for everyone in between.

## Obstacles vs objections

They sound alike and need different handling.

| | When | Who disagrees | Example |
|---|---|---|---|
| **Obstacle** | Before the ask | You do not accept what they said | "I just want some information." |
| **Objection** | After the ask | They do not accept what you offered | "I need to think about it." |

- **Deal with obstacles early.** It is far easier before a price is on the table. An obstacle left alone comes back at the end as a bigger objection. His picture: stop the zombie while it is still far away.
- **Obstacle pattern:** a light question that brings out the real reason for the call. Example: "Fair enough. What's going on that made you want the information now?"
- **Objection pattern:** agree, then ask. Example: "Of course. What are the main things you're weighing up?"
- **Smoke screens.** When discovery was shallow, the buyer gives an excuse that is not the real reason. The fix is in the questions earlier in the call, not a cleverer reply at the end. Ask why the goal matters, what changes if they reach it, and who else it affects.
- **Bring likely objections forward.** If most buyers need a partner's view, ask before the appointment whether anyone else should be there, and move the time so they can attend.

## What the buyer must believe

Assume they truly want the result. Before any close can work, three things must be true in their mind:

1. **This will get me there, in a way I am willing to go.** People want the result their own way. His example: gym members who turned down a training program gladly bought something simpler that promised the same goal.
2. **I will be supported.** By the seller's side and by the people around them.
3. **It will work for me, not only for other people.**

When a close is not landing, ask which of the three is missing and go back to it.

**Proof for belief 3.** Ask how many examples of people in their situation they would want to see before they felt sure. Then show real ones, if you have that many. If you have fewer, say so. If they stay unsure after seeing what they asked for, or it is clear no number would be enough, proof was not the real issue. Say so gently and ask what they are really worried about. It is often personal: looking foolish, being judged, failing again. Collect proof on purpose too: be there at customers' milestone moments and record them, with permission. Have the cases ready before the call, sorted by buyer type. Example: "How many other solo accountants would you want to see this work for? Three? Here are five, with their numbers." Offer a reference call only if those customers have agreed. He tells reps that a product with no real success stories is one to stop selling.

**Count the beliefs.** Before a buyer can say yes, count the separate new ideas they must accept. Aim for zero or one. Two make selling slow. Example: a nutritionist selling a meal service to offices needs the manager to accept first that food affects output, and then that this service is the one. Ask the user: "What does someone have to already believe for your pitch to make sense?" Two fixes:

- Repackage so one belief disappears, by selling into something the market already accepts.
- Run two messages in order: the first belief to cold audiences, the second to people who already accept the first. Expect it to be slower. Free content and a known name do this job before the call. Building those is in `hormozi-leads`.

## The three layers

His model: a buyer who fears a mistake hands the decision to something outside themselves. He draws it as an onion with three layers, worked from the outside in. He takes the idea from the psychologist Albert Ellis.

| Layer | The buyer points at | What it sounds like | Where the answers are |
|---|---|---|---|
| 1. **Circumstances** | Time, money, fit | "Not a good time." "Too expensive." "Not sure it's for me." | "Time", "Money", and "Fit" below |
| 2. **Other people** | A partner, a boss, staff | "I need to ask my husband." | "3. Decision-maker" in `parts/objections-and-closes.md` |
| 3. **Self** | Their own doubt | "I need to think about it." | "Avoidance: past, present, future" below |

How to use it:

- **Clearing one layer does not mean they buy.** It often means the next layer shows up. That is progress, not a setback. Ask for the sale again after each one.
- **The layer tells you how close you are.** "I need to think about it" means you are finally talking to the person who decides.
- **Agree first.** Start every answer with real agreement: "I get that."
- **Tell it as a story.** Say it as something you or a past customer went through, so it lands as a shared finding and not a judgment. The story must be true. Keep one short true story ready for each common concern, then walk the buyer forward into their own likely future.
- **Stay curious.** Never argue. When a concern makes your pulse jump, slow down and say something like "That's interesting. Tell me more."

**Asking again without badgering.** He teaches looping: after any no, ask why, resolve that one reason, then ask for the sale again, for as many real reasons as there are. Asking again with nothing resolved only annoys people. Looping is honest when each ask follows a new concern that was really resolved. It turns into pressure when the seller repeats the same answer to the same concern, or keeps going after a clear no. One calm attempt per concern still holds.

**The first loop.** His later lessons name the piece between two asks a loop, and teach them in this order: the first loop, then the general closes, then answers to specific concerns. The first loop is the same whatever the buyer said. Agree, then ask: "Do you think this could get you closer to your goal?" "Closer" is a direction, not a promise, so a yes is easy and true. On a warm yes, go ahead. Otherwise ask "What's your main concern?" and work on that. The job of any answer is not to win the point, because nobody buys from someone who just beat them in an argument. Its job is to give a fair reason to ask again. His split of how many buy at the first ask, on the general closes, and on special cases is a guess by his own account. Have the user drill the script and the general closes first.

### Time

"Not a good time", "too busy", "maybe later". Time is usually a question of priorities. Three angles:

1. **The busy season.** Ask whether they want the result to last, and whether life will get busy again. If they only learn it when things are calm, they are likely to drop it the next time things are not. Learning it while busy is what makes it stick, and busy is when help is worth most.
2. **No hours in the day.** Do not call them out. Tell a true story about finding your own wasted hours. Then the point: a good program mostly removes what is not working. They are full of activity that has not produced the result, so cutting that makes room. Only say this if your product really does replace effort and does not just add to it.
3. **"When X happens, then I'll start."** Check whether the order is backwards. If the thing they are waiting for is what the program produces, say so kindly. Example: "You'd like steadier income before you fix how you get clients. Isn't fixing that how the income gets steadier?"

If the timing truly is wrong (a birth, a move, an illness), believe them. Agree a date to talk again and keep it.

Two more concerns sound like time or stalling and are not. They need different questions.

**"Come back to me in a few months."** This usually means "this is not important enough to go first". It differs from "give me a week", which is avoiding a decision.

1. Ask: "What will you be working on instead?"
2. Ask: "Do you expect that to return more than this would?"
3. If no, this should come first. Put numbers to it with the buyer's own figures, doing the sum together, and ask whether that gain would also help their other projects.
4. If yes, ask why. If they are right, stop selling. That is the honest move. Agree when to speak again.

Do not overstate the return. Use their numbers, not yours.

**"I'll just use your free material."** Agree. It is a fair plan. Then lay out both roads: either the free material works and they reach the next problem, which you also solve, or it does not and you help with the first one. Offer to start now, and accept it if they would rather try alone first.

### Money

The short answer and the trades are in "1. Price" and "Trade, don't drop" in `parts/objections-and-closes.md`. Three extra angles from his fuller lessons:

1. **A real stake helps follow-through.** If the price feels like a lot, that can be part of why it works: people who have something riding on it tend to show up. Say this only to a buyer who can afford it. It is not a reason to stretch someone.
2. **Worth it for one result?** "If all this did was [one specific result], would it be worth the price?" A yes means the price is not the problem. Belief is, so go to "What the buyer must believe". Add a comparison only if it is true and fair.
3. **Paying in money or in time.** The lessons get learned either way: with help now, or by trial and error over years. Ask how the slow way has gone so far.

**Left out on purpose.** He also argues that people find money for a surprise bill, so they can find it for this. Used on a hesitant buyer, that is pushing someone to find money they may not have. Do not coach it. If a buyer raises a way to pay themselves, help them think it through honestly.

### Fit

"Not sure it's for me." "I don't like that part of it."

1. **New goal, new priorities.** Becoming the person who has the result means spending time and money differently. Let the buyer say what they would move to make room. Do not comment on what they spend or how they live. He does. That is pressure, and it is rude.
2. **Something has to change.** What they do now gives them what they have now, so the part they most want to keep may be part of the cause. Then the honest test: is staying the same more painful than changing? If the true answer is no, they are not ready. Say so and let them go.
3. **The perfect-fit check.** See "The hypothetical close" below.

**Name the trade.** Some buyers want the result while keeping every habit that produced the current one. A result has a fixed cost in changes, like a price tag the seller cannot lower. Say the trade plainly and let them choose: "To get this, these three things change. If that isn't a trade you want, that's fine, and then this isn't for you." It saves the buyer from paying for something they will not use, and saves the seller a refund. Ask the user: "Which change do your unhappy customers refuse to make? Say it before they pay."

If the product really is wrong for them, say so. Do not close it.

### Avoidance: past, present, future

"I need to think about it." The first answer is in "2. Stall" in `parts/objections-and-closes.md`. These go deeper. Pick the one that matches what the buyer said. Do not run them all.

**Past**

- **This is not a fast decision.** They have wanted this for a long time. Today is only the day they act. Point to what they already did to get to this conversation.
- **Name the fear.** "What are you most afraid will happen if you go ahead?" If nothing comes, offer a silly worst case so they laugh and say the real one. Often it is "I've paid for things like this before and they didn't work."
- **Burned once.** Take that seriously. Ask what went wrong last time and show, with facts, what is different here. A bad purchase cost them once. Letting it block a good one would cost them again. Only say that if this one truly is different.
- **The cost of waiting.** Ask what not deciding has cost so far. Ask it once, gently.

**Present** (they do not know how to decide)

- **Decisions need information, not time.** Walk through what "thinking about it" will really look like at home: life takes over and the choice gets made by default. The seller is the one with the answers, so the thinking is best done now, together.
- **How to decide.** Use "The decision check" in `parts/objections-and-closes.md`. For any no, ask "what makes you say that?" and listen.
- **Find out from the inside.** When there is a true trial or money-back guarantee, they are not deciding to buy for good. They are deciding to test it with a way out. State the guarantee terms exactly.
- **Three yes or no checks.** A later, simpler version of the decision check: Does this move you toward your goal? Do you trust us to do what we said? Do you think it will work for you? A no to any one is the real concern, so ask why. Three yeses leave only whether they can fund it. The earlier check asks about money directly. Use either. If the money truly is not there, stop.
- **If the concern returns after the price,** ask kindly what changed since they answered it earlier.
- **Not choosing is a choice.** For logical buyers: deciding means cutting off one option. Which future do they want to cut off?

**Future**

- **More of the same.** "It's been X years. What do the next few look like if nothing changes?"
- **Three outcomes.** They do it and it works. They do it and it does not. They do not do it. With a real guarantee the second costs them little, and only the third makes sure nothing changes. Never say "no risk" unless the guarantee truly covers it.
- **Sooner or later.** If they plan to fix this at some point, ask whether they would rather have the result sooner.
- **Closer or further.** Drop the idea that this must be the one thing that saves them. Ask only: "Does this move you closer to the goal than what you're doing now?"

If they still want time after an honest attempt, give it. Agree a day and keep it.

## Three honest all-purpose closes

Each one is a question. Each one accepts either answer. Before any of them, find what is in the way with "Five questions before any close" in `parts/reframe-and-questions.md`. A fourth, for fear, follows the three.

**The reason close.** Often the thing the buyer names as the block is the very thing the purchase is meant to fix. Example: "Being short on time is why I'd look at this. It replaces the hours going into things that aren't working." Use it only when that is true for your product. Short on time is a reason to buy a time-saver. Short on money is not a reason to spend money you do not have, so do not use this on a buyer who cannot afford it.

**The hypothetical close.** "If [the obstacle] were not an issue, would you do it?"

- Yes: that is a conditional yes. Ask what solving the obstacle would look like and build it with them, if you honestly can.
- No: the stated obstacle is not the real one. It is usually trust. Go back to "What the buyer must believe".
- The perfect-fit version: "If this were exactly right for you, would you do it?" Then: "What's the gap between that and this?" If they name something small you can truly change, change it. If they cannot name a gap, ask what else is on their mind.

**The 1-to-10 close.** "From 1 to 10, where are you on this?"

- "What would make it a 10?" They tell you what is missing.
- "Why not lower?" They tell you what they already like.
- Whatever the number, accept it. A 3 is information, not a challenge.

**Best case, worst case.** For a buyer who is scared to commit. He says this has closed more sales for him than any other.

1. Ask what they fear will happen if they buy. If they cannot say, use "Name the fear" above.
2. Walk the worst case out loud, truthfully, including the real money at risk. Where would they end up? Have they been there before and coped?
3. Walk the best case. What changes for good?
4. Ask whether that looks like a bet worth making. Accept either answer.

Example: "Worst case you're out the fee and back where you are today, which you've managed for three years. Best case the late invoices stop running your week. Is that a bet you'd take?" Saying it aloud takes the heat out of the fear. Do not shrink the worst case. The softer cousin is "Closer or further" above.

**Zoom out.** For a buyer lost in small details. Step back to the whole picture and ask what is missing: "You want steadier bookings, and that is the one thing we do. What am I missing?" Either they see the detail was small, or they name the real gap. Accept both. His follow-up line blames the buyer's past choices. Leave that out.

## What to hand back

1. The concern the user hears most, placed on the map: obstacle or objection, and which layer.
2. The earlier question that would have brought it up sooner.
3. One or two angles for that concern, written in the user's voice for their product, each starting with real agreement.
4. A true story (theirs or a customer's) to carry each angle.
5. The three all-purpose closes, worded for their product, with when not to use each.
6. Which of the three beliefs their buyers most often lack, and the proof they have for it.
7. Their stop rule.

## Mistakes to call out

- Memorising lines without understanding the reason behind them.
- Arguing with the buyer.
- Treating one cleared concern as the sale, then being thrown by the next one.
- Talking on to someone who is ready to pay.
- Leaving an early "just looking" unanswered until the end.
- Using the partner or permission arguments without believing them.
- Remarks about the buyer's spending, body, or family.
- Repeating the same answer to the same concern.
- Running every angle on one buyer.
- Using "the reason is the reason" on someone who truly cannot pay.
- Asking for the sale again with nothing resolved.
- Shrinking the worst case to make the bet look safer.
- A pitch that needs the buyer to accept two new ideas at once.
- Answering to win the point instead of to earn the next ask.
- Letting a buyer pay without naming the changes the result needs.

## Guardrails

- **Fit and means first.** These patterns are only for buyers the product truly fits and who can afford it. Never push anyone to borrow, to use money set aside for needs, or to hide a purchase from a partner.
- **True stories and true proof.** Stories told as your own or a customer's must be real. Show only real examples and say how typical they are.
- **Guarantees, trials, and cancel windows** must be stated exactly, written down, and honored without argument. Refund and cooling-off rules differ by place. Check local law.
- **No identity pressure.** Do not hang a flattering label on a buyer and then use it against them. Refer back only to goals they stated themselves.
- **A clear no ends it.** One calm attempt per concern. Thank them and stop.
- **Buyers in distress** should not be closed. Help them find a cheaper route or part kindly.
- **His numbers and stories are his history.** Many come from fitness and coaching sales. They are examples, not forecasts.
- This is not legal, tax, or financial advice.

---

# FILE: parts/objections-and-closes.md

# Objections and Closes: what to say when they hesitate

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on objections and closing language (logged in SOURCES.md).

This part covers the end of a sales conversation: concerns, the closing question, and small add-ons. Run `parts/sales-call.md` first. Most objections at the end come from something missed earlier in the call.

This part covers what to say live. What a downsell, payment plan, or add-on should be and cost is designed in `hormozi-money`.

**Honest versions only.** Some of these patterns can be used to confuse a buyer or slip a charge past them. That is not what is taught here. Each pattern below is the version where the buyer knows the price, knows what they are buying, and can say no.

## Ask first

1. What exactly did the buyer say? Get the words, not a summary.
2. At what point in the call did it come up?
3. Had the buyer agreed out loud what their problem is before you asked for the sale?
4. What did you say back, and what happened?
5. What can you truly offer if price is the barrier? (Payment plan, smaller version, a trade.)

## The ground rules

- **A concern is not an attack.** Sensible people have concerns before spending money. A question after an offer usually means interest. Brushing it off kills the sale.
- **Ask for the sale on every call.** Then be quiet and wait.
- **Find the real one.** Ask: "What's your main concern?" Handle that one, then ask again. The full set of questions is "Five questions before any close" in `parts/reframe-and-questions.md`.
- **Acknowledge before you answer.** Say back what they said and credit it before any reply below. Without that, a prepared answer sounds like arguing. See "Acknowledge, associate, ask" in `parts/reframe-and-questions.md`.
- **He sorts concerns into three kinds:** price, stall, and decision-maker. Prepare an answer for each. His fuller map, with time and fit added and the reasons behind each, is in `parts/objection-model.md`.
- **Prepare the answers ahead.** The closing moment is a bad time to invent words. The seller should know two things by heart: the short stories from the pitch and the answers to the common concerns. Drill them until they come without thinking.
- **Let the buyer do the talking.** The strongest answers are questions that let the buyer reason it through. Do not argue.
- **The decision check.** A chain of simple yes or no questions shows what is really in the way:
  1. Do you believe this can solve the problem?
  2. Do you want to work with us? Do you like how we do things?
  3. Do you have the money, or access to it?

  Three honest yeses means little is left to decide. Any no is the thing to talk about. If the answer to the third is truly no, do not push. See "Trade, don't drop" and "When to stop".

## The three objection types

### 1. Price

"It's too expensive" most often means the buyer does not yet see enough value for the price. It is a value gap more than a money gap.

1. Do not cut the price as a reflex.
2. Go back to value. Restate the problem they named, what it costs them to leave it unsolved, and what solving it is worth to them. Use their words from earlier in the call.
3. Move the talk from cost to return. A small price for nothing back is a bad deal. A larger price that returns more is a good one. Only say this if the return is real and you can support it.
4. Ask the decision check questions to see whether it is value or true lack of money.
5. If it is truly money, go to "Trade, don't drop".

Note for the coach: his fullest talk on this framework has the price answer cut from the recording. What is above is what survives across his other lessons. Do not invent more and call it his. Later lessons add more angles. They are under "Money" in `parts/objection-model.md`.

### 2. Stall

"I need to think about it" usually means fear of making a wrong choice. Waiting feels safer than deciding.

1. Do not fight it. Ask: "Of course. What's the main thing you'd be thinking over?"
2. Think it through with them now, while you are there to answer questions.
3. Run the decision check.
4. If a fear is left, ask what they are most afraid of. Often it is paying and getting nothing. Answer that fear directly with true facts: the guarantee if there is one, typical results, what happens in the first week.
5. If they still want time, give it. Agree a day to talk again and keep it.

Two concerns look like stalls and are not: "come back to me in a few months" and "I'll just use your free material". Both are under "Time" in `parts/objection-model.md`.

### 3. Decision-maker

"I need to ask my partner" or "my business partner has to agree."

1. Prevent it: near the start of the call, ask who else is part of this decision. Invite them to join if they should be there.
2. Lean on what is already agreed. Example: "Does your partner know the books have been a headache? Would they be glad to see it sorted? What do you think they'd want to know first?"
3. Help them carry the conversation home: offer a short summary, or a quick three-way call.
4. A delayed close can work when it is honest: a deposit now, the rest on a set later date, and a full cancel if the partner says no. Put it in writing and honor it without argument.
5. **If it still comes up, ask in this order** (from his later lessons):
   - "What would happen if they said no?" Some buyers say they would go ahead anyway. Then the partner was never the block. Ask what is.
   - If they would not go ahead: "What do you think their main concern would be? What would make it a clear yes for them?" Buyers often voice their own worry through the absent person. Answer that worry directly.
   - Check what is already agreed: does the partner know they are here, and know they are unhappy with the problem? Have they bought things like this before? If so, go to step 3.
6. **Size matters.** For a smaller consumer purchase, one call is usually enough. A larger business sale may truly need other people. If both people must be present, as with a house, no wording helps. Involve both earlier, and rebook if needed.
7. Never push someone to hide a purchase from a partner or to go around a business partner who has a say. He jokes about asking forgiveness instead of permission, and in later lessons tells buyers they need "support, not permission". Leave both out. If shared money is involved, encourage the conversation.

## Cheaper competitor

When the buyer says someone else does it for less. Keep the patterns. Soften the delivery: curious, not combative.

- **Their own pricing.** For a business owner who is not the cheapest in their own market, ask what they charge and whether someone nearby charges far less. Then ask why their customers still choose them. They answer their own objection. Example: "What do you charge per job? Is there someone in town doing it for half? Why do your customers stay with you?"
- **Cost versus return.** Nobody picks an investment only because the price is low. The question is what comes back for what goes in.
- **The Comparison Close** (his name):
  1. Take price out for a moment: "If both cost exactly the same, which would you pick?"
  2. If they pick you, ask why.
  3. Ask "anything else?" Prompt if needed: results, risk, track record.
  4. Tie it together: those reasons are why the prices differ.

  If they would pick the other one even at the same price, believe them. That is useful to know. Ask what the other one does better.
- **Odds of reaching the goal.** Ask how likely they are to hit their goal with each option, and what more months of not hitting it would cost them.
- **Would the best be the cheapest?** Ask whether the best provider in a field usually charges the least. Buying well once can cost less than buying twice.
- **Do not panic or match.** Some buyers will go cheap and some will come back. A rival charging very little also has little money to spend on finding customers. Send pricing strategy to `hormozi-offers`.

Only compare on things that are true. Do not make claims about a competitor that you cannot back up.

## Sell the position you hold

For "why you and not the bigger firm?" and for the reverse. Every position has an upside and a downside. Name the true upside of yours and the true downside of the other.

Ask the user: "Are you the small one or the big one in this sale? What does that let you promise that the other side cannot?"

- **New and small:** one of very few clients, the owner's full attention and a direct line to them, flexibility. At a large firm the buyer may be one account among hundreds, handled by a junior. So the true comparison is the owner against whoever would be assigned, not firm against firm. Have the user write down one factual edge the leader could not dispute.
- **Big and established:** a proven record, lessons from many accounts, a specialist for each job, cover when demand surges, and good odds of still being here in years.

Example: a two-person web studio wins a clinic by offering the owner's mobile number and same-day changes.

Promise only what is true and can be kept. If "you'd be one of three clients" is said, it must stay true. Describe the other side fairly, with no invented faults.

## Trade, don't drop

When money is the real barrier, do not lower the price for nothing. A free discount makes the first price look made up and makes the seller look desperate. Give something only in exchange for something.

**Things the buyer can give** (have these ready before the call):

- A longer commitment.
- A written or video testimonial at the end.
- A review.
- Bringing a friend who also buys.

He prefers asking the buyer to do more over removing parts of the offer, so they still get the full thing.

**How it sounds live:**

1. Lead with the main offer. Step down only when price is truly the barrier.
2. Offer one step at a time: a lower price in exchange for one condition. Example: "I can do it at the lower rate if you stay for the full twelve weeks. Is that fair?"
3. Ask "does that seem fair?" and wait.
4. If no, try the next trade. His ladder ran from a longer commitment, to pay-as-you-go to prove yourself, to a testimonial, to bringing a friend.
5. On a yes, go straight to a small next step: the start time, then payment.
6. Stay light and on their side. Never clingy.

**Why a trade is fairer too:** if another customer asks why someone pays less, there is a true answer. That person agreed to do extra things.

**Honesty rules for trades:**

- The condition must be real and you must collect it. A "condition" nobody checks is a discount in disguise.
- Any reason you give must be true. Do not say "this only covers my costs" unless it does.
- Two buyers on the same terms pay the same price.
- A testimonial must be the customer's honest view. Do not require a positive one. Paid or rewarded reviews often must be disclosed, and some review sites ban them. Check the rules.
- A lower step is a foot in the door. Good service after it earns the right to offer more later.

Which downsell steps to build, and at what prices, is designed in `hormozi-money`.

## How to word the closing question

Questions on a call do two jobs. **Mining questions** pull out information. **Agreement questions** put a statement on the table and ask the buyer to agree. The wording below is only for agreement questions. Never use it when gathering facts.

| Wording | Example | When |
|---|---|---|
| **Yes-based** | "Are you excited to get started?" | Hardest to get. It asks the buyer to commit to being keen. Use rarely. |
| **Fairness-based** | "Does that seem fair?" | A lower bar than "do you want to buy". Best right after you gave something real. |
| **No-based** | "Would you be against starting this week?" | "No" feels safe to say. Good for a wary or tired buyer. |
| **Either/or** | "Mornings or afternoons for the first session?" | After they have agreed to buy, for small choices. |

How to use them:

1. Do not reword every question. Pick the few milestone questions in the script: moving ahead today, the paperwork, payment.
2. After asking, stop talking.
3. On "that's fair" or "no, I'm not against it", confirm in plain words before any money moves: what they are buying, the price, and when they will be charged. Then take payment.
4. Either/or is honest when both options are things the buyer has already chosen to do, or when "neither" is easy to say. Using it to skip the question of whether they want to buy at all is the dishonest version.

These wordings make it easier to say something the buyer already feels. They do not create a yes that is not there. "I'm not against it" is not consent to be charged. The plain confirmation in step 3 is.

## Add-ons, said honestly

For small, simple extras that go with what was just bought. Not for the main offer and not for complex sales.

**How to find the add-on:** ask what customers usually go and buy next because of buying from you. Offer the natural next thing yourself.

**The honest pattern:**

1. Offer it right after the main purchase, in the same sitting.
2. Recommend it by name, say what it is for in one line, and say the price. Skip the technical talk. He found long explanations sold nothing.
3. Ask a simple choice or a light closing question. Example: "Most people starting out add the cleaning kit, which is twelve dollars. Do you want the small one or the large one, or would you rather leave it?"
4. A no-based finish is fine once the price is known: "And nothing else on top of that today?"
5. If they ask which you would pick, tell them truthfully.
6. Confirm the total and how it will be charged. Using a card already on file needs their clear OK for this charge.
7. Then stop selling. More choices after a yes invite second thoughts.

For recommending several items at once, or when the payment step goes wrong, open `parts/trust-and-payment.md`.

**What is left out on purpose.** He says plainly that some versions of this work because the buyer does not notice they are being sold, and one of his stories folds a paid extra into the standard description of a service. Do not teach that. A buyer who finds a charge they did not knowingly agree to will ask for refunds, dispute the payment, and stop trusting the business. The honest version still sells, because the timing and the simple wording do most of the work.

His take-up numbers for these patterns are very high. They are his stories. Do not quote them as what the user will get.

Add-ons matter because the extras often carry more profit than the main item. What to offer and how to price it is designed in `hormozi-money`.

## Full pitch or no pitch

For talks, webinars, events, and content, where one person speaks to many.

**No half measures.** There are two good modes: give value and ask for nothing, or make a complete, prepared pitch. The losing mode is in between: a rushed, apologetic ask tacked on at the end.

**Signs of a half pitch:**

- Skipping the story and set-up because "you know this already".
- Racing through slides.
- Dropping the guarantee, the bonuses, or the reason to act now because the audience is "advanced".
- Mentioning the offer in the last few minutes with no lead-in.
- Getting short with people who ask questions.

**Smart audiences still need the full structure.** The parts of a pitch are how people weigh a decision. Knowing how they work does not remove the need for them.

**Goodwill works like a bank balance.** Each useful free thing is a deposit. Each ask is a withdrawal. Withdraw rarely, and make it one clear, serious ask, not many small nibbles. His default is to keep giving. Give long enough and people often start offering business without being asked.

**Decision rule:** ask the user, "Is today a deposit day or a withdrawal day?"

- Deposit day: no mention of the offer at all.
- Withdrawal day: prepare the whole pitch (problem, story, offer, bonuses, guarantee, a true reason to act now, one clear next step) and give it full effort. Questions afterward are buying questions. Answer them with care.

The pieces of the offer are built in `hormozi-offers`. Any reason to act now must be true.

## When to stop

- If the buyer refuses every step, it was not about money. They were lost earlier in the call and want to leave. Let them go kindly. Then find the earlier moment in the recording and fix it for next time.
- A clear "no" ends the pitch. Thank them. Ask if they would like to hear from you again, and respect the answer.
- If the product is not right for them, say so.
- If they honestly cannot pay, do not push them toward debt. Point them to a cheaper or free option if one exists.
- One calm attempt per concern is enough. Asking the same thing a third time is pressure, not persistence.

## What to hand back

1. The user's top three concerns, each with a short prepared answer in their own voice.
2. The decision check questions, worded for their product.
3. A list of real trades they can offer, with the condition for each and how they will collect it.
4. Their three or four milestone questions, reworded (fairness-based or no-based), plus the plain confirmation line said before payment.
5. One honest add-on line with the price in it, if they have an add-on.
6. A stop rule: when the seller ends the pitch.

## Mistakes to call out

- Dropping the price with no condition.
- Arguing with the buyer instead of asking questions.
- Making up answers on the spot.
- Treating questions after the offer as insults.
- Asking "are you excited?" style questions that demand a big yes.
- Using no-based wording on fact-finding questions, or on every question.
- Asking "do you want this?" with a long technical pitch for a small add-on.
- Selling on after the yes.
- Half-pitching to an audience.
- Matching a cheap rival's price.
- Finding out about the partner at the very end.
- Treating "come back next quarter" as a stall instead of asking what comes first.
- Arguing with "I'll use your free stuff" instead of agreeing.
- A small firm pretending to be big, or a big one pretending to be personal.
- Charging different people different prices for the same terms.

## Guardrails

- **Price and terms out loud before payment.** The buyer must know what they are buying, what it costs, and when and how they are charged. No extras folded in without being named and priced.
- **Card on file is not a blank check.** Each new charge needs clear consent.
- **True reasons only.** Stated reasons for a price, a discount, a deadline, or a limit must be true.
- **No pressure tactics.** No wearing people down, no guilt, no refusing to end the call. The buyer's right to say no is part of the process.
- **Deposits and cancel promises** must be written down and honored. Refund and cooling-off rules differ by place.
- **Testimonials and reviews** given in exchange for a lower price may need to be disclosed and must be honest. Check the rules that apply.
- **Financing and payment plans** can be regulated. Do not push a buyer into debt they cannot carry. Send the design to `hormozi-money` and the terms to a lawyer.
- **Recorded calls** may need consent. Check local law.
- This is not legal, tax, or financial advice.

---

# FILE: parts/pipeline-and-follow-up.md

# Pipeline and Follow-up: the closer's off-call work

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales teams and follow-up (logged in SOURCES.md).

This part covers what a closer (the person who runs the sales call) does when not on a call: notes, the order to work the list, the end-of-day routine, what happens between booking and the call, no-shows, a follow-up sequence for people who went quiet, asking for a referral after payment, and a daily block of finding their own business. Pipeline means the list of open prospects. The earlier teaching on calendars, speed, and show-up is in `parts/between-calls.md`. Where the two differ, the section says when to use which. The setter's side is in `parts/setting-and-qualifying.md`.

His principle: everything off the call exists to get more conversations and better ones.

## Ask first

1. Is the closer's time between calls written down, or left to them?
2. Could a colleague read one of your customer records and know the story in 30 seconds?
3. What happens in the first ten minutes after someone books?
4. What happens after a no-show? After a "let me think"?
5. What proof (a customer result, a review) do you have for each common concern?
6. When does the team ask for referrals?

## Why this comes before closing skill

Compare the size of the gaps. A great closer against a decent one might be eighty percent against fifty. Reaching half of new leads against one in ten is a five-fold gap. So fix speed and follow-up before closing technique.

- **The simplest version:** one person whose only job is to call each new lead the instant it arrives.
- **Decision rule:** test first. For two weeks, have someone (the owner, if there is no one else) call every new lead at once, and count the extra sales. Work out what they are worth in gross profit (sales minus the direct cost of delivering them). If that is more than the full cost of one wage, hire the person. Check that delivery can handle the extra customers. He talks of two to four times more sales. Do not plan on that.
- **Half-finished bookings:** when someone starts to book and stops, call and pick up where they left off, but only if they gave their number and agreed to be contacted. Someone who typed a number and left the page has not agreed. "I saw you started booking the intro visit. What time suits you?"
- **Measure the right thing.** When the first purchase is a cheap entry offer, the number that matters is the share who go on to take the main offer, per rep. A big gap between the owner's rate and the staff's often means staff are not asking.

If a buyer asks why a card is needed to book, give the true reason: what it holds, and what it will and will not be charged for. The set-up steps are in "Answer a new lead in under a minute" in `parts/between-calls.md`. His ratios are examples.

## The closer's off-call hours

Three fixed blocks: notes, the outbound block (below), and training. Every other gap between calls goes to the list.

**Call notes.** After every contact, a short note in a standard format in the customer record. The next person should have the picture in 30 seconds. The buyer never has to repeat themselves, and the closer walks in knowing the likely concerns and which customer story fits.

**The list, in a fixed order:**

1. People booked who have not yet been spoken to.
2. Booked follow-up calls.
3. People who showed and did not buy.

**End of day:**

1. Tag the outcome of every call. The tags sort tomorrow's list, so nobody spends the morning deciding who to call.
2. Update notes.
3. Check that everyone who asked not to be contacted was removed at the time they asked.
4. Clear every unanswered lead message.
5. Submit the day's worst call for review.

**When to use which.** "The off-call list" in `parts/between-calls.md` gives a six-step checklist (follow up, confirm, pull forward, release, phone new bookings, prepare). Use it for a rep who does both setting and closing, or a small team. Use the order above where setters handle first contact and closers work a pipeline. Both agree on the rule: a written list, worked top to bottom.

## Book, pull forward, confirm or release

1. **The moment someone books:** call twice in a row, then text. Offer to hold the call now or today. A call held now cannot be missed, interest is highest, and the later slot frees up.
2. **No answer:** send three short texts. One asks about the problem they came with. One asks whether they got to the pre-call material. One offers two real times today.
3. **The three-way thread.** Right after booking, the setter starts a group message that introduces the closer by name. The closer replies within minutes. A slow reply here is a hidden cause of no-shows.
4. **Still silent as the call nears:** ask them to confirm, and say plainly that an unconfirmed slot will be released. If no reply, release it and offer to rebook. An empty hour costs a closer more than a reschedule.
5. **On the morning:** the closer sends one customer story and points to the part that matches this buyer.

**When to use which.** "Show-up steps" in `parts/between-calls.md` says to keep an unconfirmed slot and book a second person into it. His later practice is to release it. Release when the calendar is full and same-day demand can refill the hour. Keep and double-book when slots are plentiful and a second rep is on standby.

Honest wording only. Say "I'll release the time unless you confirm." Do not say someone else asked for the slot, or that a slot just opened, unless it is true. He words one first text to look like a routine reminder so phone filters let it through. That is left out.

## No-shows

A no-show is not a no. Most are life getting in the way.

1. **Give an easy way back.** Something like "No problem, things come up."
2. **Offer two new times.**
3. **Follow up for two weeks.** His pace is daily for the first week, then less often. That is the ceiling, not the goal. Keep it to one touch a day, mix calls and messages, and stay within local limits.
4. **Stop at a clear no** or a request not to be contacted.

## The four-rung follow-up

For people who showed and did not buy, or who went quiet.

**First two weeks, direct.** Straight after the call, send a short note: good to talk, and the problem is fixable, with one piece of proof matched to their concern. Send one more useful message before the booked follow-up call. Keep asking directly for about two weeks.

**After that, one rung at a time.** Work newest leads first, back about 60 days. Call before texting.

| Rung | What it is | Example |
|---|---|---|
| 1. Value | A relevant result, tied to what they said | "You mentioned the slow season. Here is how a customer in the same spot handled it." |
| 2. Check-in | A question about what you sent | "What questions came up when you looked at it?" |
| 3. Bump | Their first name and a question mark. Then one plain question. | "Should I take it this isn't a priority right now?" |
| 4. Re-offer | A real opening this week | "I have Thursday at 2 free if you want to pick this up." |

**Then stop.** If all four rungs get no reply, send one last note saying you will not keep chasing and how to reach you. After that, only write if they agreed to receive your general emails.

Much of this can be automated, as long as automated messages do not pose as personal ones.

Ask: "What proof do you have for each common concern?" Rung 1 depends on it. No proof means the first job is collecting some.

How this fits "Follow up" in `parts/sales-call.md`: that section says to keep following up and why. This is a sequence to do it with.

## Ask for a referral right after payment

A buyer who has just decided is at their most positive, so this is a good time to ask. Confirm what they bought and what happens next first. A rushed ask can still sour a new customer.

1. **A true compliment, then ask for a name.** "You're the kind of customer we do our best work with. Who else do you know in the same position?" Add a true reason if there is one, such as people who start together sticking with it longer.
2. **Ask for the introduction as a group text,** after they have checked that their friend is happy to be put in touch. Word it so that no is an easy answer: "Would you be against putting the three of us in a group text?"
3. **Hand them a ready message** to paste.
4. **On a yes,** ask straight away: "Anyone else come to mind?"

If time runs out, new buyers go to the top of tomorrow's list for a referral call. So does anyone who sends a thank-you message.

He says referred buyers close more easily and push back less on price, and that this habit brings in a large share of his team's sales. His claim.

How this fits "Ask for a referral on every call" in `parts/between-calls.md`: that section asks everyone, buyers and non-buyers, during the call. This adds a fixed moment and the group-text steps. Do both. His second attempt, which pretends a boss will be angry if the rep does not ask, is left out.

## The outbound block

Outbound means the rep makes the first contact. Block every closer's calendar for about two hours, in the window when buyers answer most, to find their own business. A solo owner with no spare two hours starts with thirty minutes a day.

**Why:**

- Skills stay sharp.
- Closers remember how much work fills their calendar.
- Setters see the top people still doing it.

**Watch each closer's count of self-booked calls.** When it falls, ask why first. It may be effort, a worn-out list, or a full calendar. His bar is that self-sourced deals cover the closer's base pay. His example.

**Pay.** Deals a closer sources alone can pay a higher commission, since there was no marketing cost. See "Set commission backwards" in `parts/sales-pay.md`.

**The daily list** for every rep after training:

1. A short study of the buyer and the product.
2. One role-play.
3. One recording review or live shadow.
4. The outbound block.

Reps post in the team thread when each is done.

## What to hand back

1. A note format for the customer record.
2. The list order and the end-of-day routine, written for the user's team.
3. The messages for the first ten minutes after booking, the confirm-or-release message, and the no-show message, all in the user's own words.
4. A four-rung follow-up sequence, with the proof to use for each common concern.
5. The referral ask, the group-text line, and a paste-ready message.
6. The outbound block: when, how long, and the number watched.
7. A list of what needs a legal check: contact rules, opt-outs, referral rewards, commission terms.

## Mistakes to call out

- Hiring another closer when most leads are never reached.
- Off-call time left undefined.
- Notes that make the buyer repeat themselves.
- Reps choosing who to call each morning from memory.
- A booking that hears nothing from a person until the reminder.
- A closer who takes hours to reply in the introduction thread.
- Holding an unconfirmed slot empty.
- Treating a no-show as a no.
- Following up with "just checking in" and nothing useful.
- Following up after a clear no.
- Saying a slot opened or someone wants the slot when it is not true.
- Never asking a new buyer for a referral.
- Closers who wait for leads to be handed to them.

## Guardrails

- **Honour opt-outs at once.** A request not to be contacted ends every sequence, automated or not.
- **Contact rules** for calls, texts, and automated messages (consent, calling hours, frequency, do-not-call lists) differ by place. Check before setting up instant calls, repeat texts, or automation.
- **Scarcity and timing claims must be true.** Offer only real openings. Never invent another buyer or a cancellation.
- **Do not disguise messages.** No wording built to slip past filters or to look like something it is not.
- **Proof must be true** and shared with the customer's permission.
- **Compliments and reasons must be true.** If the reason for a referral ask is not real, drop the reason.
- **Referral rewards** must be clear and allowed for the user's kind of business.
- **Card details at booking:** say why they are taken and what will be charged. Check payment and consumer rules.
- **Commission terms** for self-sourced deals need writing and a legal check.
- **Recording and reviewing calls** needs consent in many places.
- **His numbers are his history.** Reach rates, attempt counts, referral share, and the wage rule are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/pre-call-video-and-quoting.md

# Pre-Call Video and Quoting: teach before the call, quote live

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales videos, qualifying, junior reps, and quoting custom work (logged in SOURCES.md).

This part covers what the buyer learns before a seller speaks, what job a junior rep does on the call, and how a price for custom work is given. It comes from his 2025 and 2026 lessons. Why to move repeated explaining into a recording is in "Fixed material before the call" in `parts/between-calls.md`. The qualifying checks and the booker's line are in `parts/call-setup-and-opening.md`.

**Honest versions only.** In one of these lessons he calls the comparison questions "planting doubt", makes up statistics about rivals, and suggests offering an add-on because most people turn it down. None of that is taught here. Say only true things about your own service, and let the buyer choose.

## Ask first

1. How many conversations does a sale take today, and how long is each?
2. Which questions do buyers ask on nearly every call?
3. How many days pass between an enquiry and the first meeting? Between the meeting and the quote?
4. How does the price reach the buyer: live, or in an email or document?
5. Who takes the calls, and how experienced are they next to the buyers?

## Two levers: qualify and educate

Deciding takes a moment. Getting the information takes the time. Long sales cycles are mostly information arriving slowly. Any sales process has two levers:

- **Qualify:** the right people turn up. See "Free sales call, qualified on ability to pay" in `parts/call-setup-and-opening.md`.
- **Educate:** they arrive ready to decide.

If sales need several calls, run long, or draw the same questions each time, educate more before the conversation. More steps before the call can raise the cost of each lead and lose some people who never finish. It can still raise profit, because sellers spend their hours on buyers who are ready. He says it never lowers sales unless the product is weak. Treat that as his view and measure it.

## The sales video outline

One short recording per touchpoint: before the first call, before a proposal or upsell talk, before a renewal review. His lengths vary between lessons, from about three minutes to ten. Shorter for warm leads with a call to follow.

**What goes in, in order:**

1. A brief hello: who it is for and what you do.
2. The promise, and the pain it avoids.
3. Proof from customers like the viewer.
4. How the trade usually does it, and how your way differs.
5. The questions buyers ask most, in their words. Give each one four beats: what people think, why that is off, what is true, and proof.
6. The price range, and the cost set against what it returns.
7. What to bring or do before the call.

**How to make it:**

1. List the common questions and concerns from recorded calls.
2. Record plain answers. Ship a decent first version.
3. Send it to every prospect.
4. When a new question keeps coming up, record a short addition.

**Getting it seen:**

- Put it on the page straight after booking, and follow up before the call. If a rep books by phone, offer a choice: watch it alone or watch it together.
- Put one tiny action in the video, such as "text me your date and head count". A reply shows they watched.
- If they arrive without watching, play it then. It heads off the repeated questions, and every call starts from the same place, so one script works. The booker's line for this is in "Getting the pre-call video watched" in `parts/call-setup-and-opening.md`.
- Make a separate short one for a decision-maker who will not be on the call.
- When the buyer is already on site (a waiting room, a queue, a home visit while the quote is prepared), play it there. Nobody drops out.

Example: a fencing firm records six minutes. It covers who they fence for, three local jobs, why they set posts in concrete, the four questions every homeowner asks, and the price range per metre.

His claims that this cuts the number and length of calls are his estimates. The video must make only the claims a seller could honestly make live.

## The process frame for a junior rep

A founder sells as the expert. A junior rep cannot do that with an experienced buyer. Give the rep a different job: checking fit.

- **Front desk, not surgeon.** The rep's job is to see whether this person is right for the specialists. The rep does not do the specialist's work on the call.
- **Nobody prescribes before looking.** When asked "what exactly will you do for me?", the honest answer is that the exact fix comes after a proper look. The rep can confirm the problem and explain the process.
- **Point to the real expert.** "For that you'd work with our head of installs, who has done this for forty clinics." It makes the rep credible and sets up the person who will deliver. It must be true.
- **Let the material do the teaching.** Product knowledge, proof, and trust are built before the call by the video. The rep then practises only the last short step: confirm the problem, match it to the offer, ask.

Ask the user: "What must a rep know to check fit, and what can the video do first?" How this sits with building a script for an ordinary rep is in "Build it for the average rep" in `parts/sales-team.md`.

## Widen the picture before quoting

A price shopper arrives comparing one number. The seller knows everything that sits behind that number. Before quoting, ask preference questions so the buyer sees it too.

1. Cover the logistics: what, where, when.
2. Ask one question for each real part of the service that cheaper options tend to leave out. "Does it matter to you who comes into your home?" "Do you already have the materials?" "Do you want a fixed price or an hourly estimate?" Note which ones they care about.
3. Quote. Then list back the parts they said mattered.
4. If they say they are on a budget, step down to the standard option and say what it leaves out.
5. If they say someone is cheaper, agree that a lower price is fair for a service without those parts, and let them choose.

The aim is for the buyer to see they would get less for less, not the same for less. He prefers this to price matching. More answers for this concern are in "Cheaper competitor" in `parts/objections-and-closes.md`.

Ask only about things you truly do. Say nothing about a rival that you cannot check. Run "The help or manipulation test" in `parts/trust-and-payment.md`: if the buyer would be fine with the cheaper option, tell them.

## Quote live and fast

For custom work, do not send the price in an email or a document and wait. Say it live, then send the same price and scope in writing straight away, so the buyer can check it and compare.

- **Give it live,** on a call, on video, or in person. Worries get answered on the spot. Scope can be added or cut with the price changing in front of the buyer.
- **Give it quickly.** A week's wait for a quote tells the buyer what working with you will be like. Aim for the same day. A price calculator helps. See "A quoting tool for custom jobs" in `hormozi-offers`.
- **If a second call is needed, book it before hanging up.** "I'll have it tomorrow. What time suits you?"
- **For visit-based trades,** play the proof video on a tablet while preparing the quote, then give the price there in person.

**When a written quote comes first.** Tenders, purchasing departments, and some trades require one. Send it, and book a call to walk through it. A buyer who says they only want the price by email gets the price by email.

**Days to the first meeting.** Buyers in pain who are booked weeks out keep shopping. Ask: "How many days from enquiry to first meeting?" His looser target for appointment businesses is under a week. The stricter rule for sales calls, same-day and next-day slots only, is in "Open more slots, sooner" in `parts/between-calls.md`. Use the strict one where the calendar allows. Speed to a new lead is in "Answer a new lead in under a minute" in the same part.

His claim that in-person quotes close several times more often is his claim. The show-rate lift he mentions is one guest's result.

## The one-call close for custom orders

For a shop that also sells a custom or made-to-order option. Build the whole path before sending traffic to it.

1. **A custom-order button** on every product page, and a banner that stays in view.
2. **One step:** a short form plus a calendar booking.
3. **A video right after booking** (see "The sales video outline"), ending with price ranges and what to bring to the call.
4. **Friendly texts** that confirm budget, who decides, the need, and timing. Invite the other decision-maker.
5. **Say in advance what the call is:** a sales call to get the order right, where they can place it if they are happy. If there is a saving for ordering on the call, state it before the call and give the true reason, such as less back-and-forth admin.
6. **On the call,** show options, give ranges, and ask when they need it.
7. **Offer two ways to pay** and take payment. See "Taking payment at the close" in `parts/trust-and-payment.md`.

Example: a sign maker adds a "custom size" button, a three-question form, and a five-minute video showing materials and price bands. The call is twenty minutes with the proof on screen.

His guess for the close rate in this lesson did not come true. The owner later reported a much lower rate after raising prices. Do not forecast a rate. Have the user measure theirs.

## What to hand back

1. A video outline for the user's main touchpoint, with their real top questions in the four-beat shape.
2. The tiny action that shows it was watched, and what happens when it was not.
3. A fit-checking script frame for junior reps, with the true line about the expert.
4. Preference questions for each real part of the service, and the list-back line after the quote.
5. Their days from enquiry to meeting and from meeting to quote, with a target for each.
6. For custom orders: the seven-step path, with the on-call saving only if it is real.

## Mistakes to call out

- Three calls to close when a six-minute video would answer the repeated questions.
- Sending a video and never checking it was watched.
- A junior rep trying to out-expert a senior buyer.
- Quoting one number to a price shopper with no questions first.
- Questions about parts of the service that are not real, or doubts planted about a rival.
- Emailing a quote and waiting.
- A week between the visit and the price.
- Ending a call that needs a follow-up without booking it.
- Sending traffic to a custom-order page before the path behind it exists.

## Guardrails

- **The video is a sales claim.** Everything in it must be true, proof must be real and typical or labelled, and customers shown must have agreed.
- **Price ranges and savings must be real.** An on-call saving is stated before the call, has a true reason, and is not a made-up deadline.
- **Nothing false about rivals.** Compare only on facts about your own service that the buyer can check. Invented statistics are lies.
- **What is said about the expert must be true:** their role, their record, and that the buyer will actually work with them.
- **Regulated professions.** Where advice itself is the regulated product, replacing paid consultations with a sales call may not be allowed. Check the rules of the field.
- **Written terms and the right to cancel.** Some places require a written estimate, and many give a cancellation right for sales made in the buyer's home or at a distance. Custom-made goods may be treated differently. Check, and tell the buyer before they pay.
- **Texting and calling leads** needs consent in many places. Check local law.
- **Payment** follows the rules in `parts/trust-and-payment.md`: price and terms out loud, a clear yes to each charge.
- **His numbers are his history.** Several in these lessons are guesses, and one did not hold. Examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/reframe-and-questions.md

# The Reframe and the Questions: how to reply before you answer

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on handling pushback and buyer questions (logged in SOURCES.md).

This part covers the few sentences a seller says right after a buyer says anything other than yes, and the questions that find what is really in the way. Use it before any answer in `parts/objections-and-closes.md` or `parts/objection-model.md`. If a team says the closes "feel harsh" or "sound scripted", the fix is usually here.

**Honest versions only.** Questions are for understanding, not for dodging. A direct question about price, terms, or what is included gets a direct, true answer. Every customer, story, and quote mentioned must be real.

## Ask first

1. What did the buyer say, word for word, and what did you say straight back?
2. Who asked more questions in the first half of the call, you or the buyer?
3. Which buyer questions throw you?
4. Do you have real stories of similar customers to draw on? Which ones?
5. Is this a one or two call sale where one person can decide? (He says these methods mostly do not fit long committee purchases.)

## Acknowledge, associate, ask

His later lessons hold that strong closers ask for the sale more often than others, and that this only works if each ask costs no goodwill. This is the one to three sentences that make that possible. A prepared answer fired straight back sounds like arguing.

1. **Acknowledge.** Say back what they said, in your own words. It shows listening and buys seconds to think. If you blank, slowly repeating their question does the same job.
2. **Associate.** Tie the worry to something good and true: "fair question", or "the clients who do best with us check that first". A step away from buying gets relabelled as a careful step toward it.
3. **Ask.** The next question, or the close.

Example: "So you're wondering how long setup takes. Good thing to check. What deadline are you working toward?"

- The association must be true. Do not say "our best clients ask that" unless they do.
- Near the end, the label can come back honestly: a careful person acts once the facts are checked. Do not use it to corner anyone. See "No identity pressure" in `parts/objection-model.md`.
- When someone is teetering, two or three different angles on the same concern in a row is the limit. Then accept the answer.
- If a point feels too harsh to say, the first two beats were probably skipped.
- **Join with "and", never "but".** "But" cancels the agreement that came before it.
- **Never prove the buyer wrong.** That wins the point and loses the sale. Ask a question that gives them an easy way to change their own mind. People defend against a statement more than against a question. The exception is a fact that matters: if the buyer has the price, the terms, safety, or what is included wrong, correct it plainly.

**How this sits with "one calm attempt per concern".** The earlier rule in "When to stop" still holds. Asking again is fine after a new concern has really been resolved. Repeating the same answer, or going on after a clear no, is pressure.

The rapport-building cousin, "Acknowledge, compliment, ask", is in `parts/trust-and-payment.md`.

## Five questions before any close

Before reaching for a close, find out what is in the way. A question keeps the talk open where a disagreement tends to close it. When stuck, ask another question. Mild first, sharper only once there is rapport:

1. "What's your main concern?"
2. "What are you weighing up to make this decision?"
3. "What would make this a yes?" If they cannot say, offer to share what others usually weigh.
4. "What would make it a no?" If they do not know, say that being nervous about deciding is normal.
5. Late in the call: "What are you most afraid will happen?" He finds this reaches the real issue fastest. Use the answer to deal with the worry, never to feed it. What to do with the answer is "Best case, worst case" in `parts/objection-model.md`.

**Flat statements are openings.** Worked patterns:

- "It's not a good time." Acknowledge, credit them for thinking ahead about doing the work, then: "What would make it a good time?"
- "I need to ask my partner." Agree it is sensible, then: "Which parts do you think they'd push back on?" A vague exit becomes specific points. More in "3. Decision-maker" in `parts/objections-and-closes.md`.
- "I don't like that feature." Light agreement, then: "What is it about it?"

**A reaction is not a refusal.** "That's a lot" is often only a reaction. Agree and carry on. Do not spend closes on someone who was going to buy. "I can't afford that" is different: it is a fact to respect. And when they say yes, stop selling. Confirm what they are buying, the price, and the terms, then take payment.

Drill these until no common concern is a surprise. The seller has had this talk a thousand times. The buyer is having it once. Be the calm one.

## Ask about the question first

Some buyer questions are blind: any answer gets judged against a standard the seller cannot see. "How many days are you open?" "Which certificates do your trainers hold?" Answering cold is a dice roll.

1. **Find the standard.** "What were you hoping for?" or "What are you trying to avoid?" Often there is no fixed standard. They asked because they felt they should.
2. **If the true answer matches, say so.**
3. **If it does not,** agree their standard is a good one, ask why it matters to them, and answer the worry underneath with true facts. A certificate question is usually a safety question, so give the safety record. Then say what the business does have and why it chose that. If a licence or certificate is required by law, or the buyer needs that exact one, say plainly whether you have it.
4. **Then ask:** "If we got you to the same result, would the route matter?" A detail objection is sometimes "I want your result, done my way". Then explain, with true reasons, why you do it differently. Sometimes the detail really does matter to them, and a no is the right answer.

- **"What makes you different?"** Do not ramble. Ask "What are you looking for?" then "Why does that matter to you?" Then present only the true parts of the service that match.
- **If they press for something that cannot be known before starting,** say so. Nobody can honestly prescribe before examining.
- **Do not end with "Do you have any questions?"** It invites doubts and hands over the lead. Ask a question that moves forward. A question the buyer raises at any point gets a true answer. Before payment, do check one thing: "Is anything about the price or terms unclear?"
- **One clarifying question, then the straight answer.** Never claim something you lack. Price is never dodged. See "Don't pitch until you expect a yes" in `parts/sales-call.md`.

## Deliver a hard truth through a third party

Sometimes the seller must challenge a belief, for example that the buyer's problem is priorities and not time. Said straight it can cost the sale, most of all when a young rep tells an older, successful owner "let me coach you".

Ask permission, then route it through someone else:

- **Another prospect:** "Someone asked me exactly this last week. Can I share what I told them?"
- **A past customer in a similar spot:** "One of our clients asked that before starting. Can I tell you what happened?"
- **An authority:** "Our founder said something about this recently. Can I pass it on?"

The rep becomes the messenger and can be blunt about the other person's case without insulting this buyer.

- **"Can I be direct?"** works when the buyer already sees the seller as the authority. A junior seller facing a senior buyer should borrow authority instead.
- **Say what a concern means before the buyer decides it means no.** "I already have a provider" can honestly be met with "most people who switch to us did too, so you'd see the difference quickly", if that is true.
- **A story for each common concern.** Keep one short true story of a similar customer per concern, ready before the call.
- If no true case exists, do not use the device. An invented "other prospect" is a lie.

## What to hand back

1. An acknowledge, associate, ask line for each of the user's top three concerns, with a true association.
2. The five questions in the user's own voice, in order.
3. A list of the blind questions their buyers ask, with the worry behind each and the true answer.
4. One real third-party story per common concern, and who it is about.
5. A drill plan: which concerns to practise until none is a surprise.

## Mistakes to call out

- Firing the prepared answer straight back with no acknowledgement.
- Praise that is not true ("great question" to everything, "our best clients ask that" when they do not).
- Answering a blind question cold.
- Using questions to avoid a direct question about price or terms.
- Sharp questions before any rapport.
- "Let me coach you" from a junior rep to a senior buyer.
- Invented customers, prospects, or quotes.
- Treating "that's a lot" as a refusal and unloading closes.
- Talking on after the yes.
- Ending with "any questions?"

## Guardrails

- **True associations and true stories.** Every third party named must be real, and customers' details need their permission.
- **No dodging.** After one clarifying question, a factual question gets the factual answer. The buyer hears the price and terms before paying.
- **Qualified buyers only.** These moves are for people the product fits and who can afford it. See "The help or manipulation test" in `parts/trust-and-payment.md`.
- **A clear no ends it.** A few angles on one concern is the limit. No wearing people down.
- **No identity pressure.** A flattering label is never used to corner a buyer.
- **His numbers and stories are his history.** Examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/sales-call.md

# The Sales Call: how to run a sales conversation

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales conversations (logged in SOURCES.md).

This part covers one conversation between a seller and a buyer, by phone, video, or in person. For what happens before the call and in its first minute, open `parts/call-setup-and-opening.md`. For selling a whole plan instead of single visits, open `parts/diagnostic-sale.md`. For what to say when they hesitate, open `parts/objections-and-closes.md`. For getting other people to sell, open `parts/sales-team.md`.

## Ask first

1. What do you sell, to whom, and at what price?
2. How does a sale happen today? (Call, video, in person, how long.)
3. Out of the last 10 conversations, how many bought? Where did the others drop off?
4. Do you have a script or a recording? Ask to see or hear it.
5. Do you honestly believe the product helps the people you sell it to? How sure, from 1 to 10?

## Step 1: Check the pipeline before the call

Before blaming the seller or the words, check five things line up. He calls these the five Ps: the right **promotion**, reaching the right **prospect**, at the right **price**, for the right **product**, through the right **process**.

- If one of the five is off, fix that first. A script cannot rescue the wrong buyer or a broken offer. Offer and price problems go to `hormozi-offers`. Lead problems go to `hormozi-leads`.
- If all five are right and a proven script still fails, the problem is delivery: how it is said and how much the seller believes it. Go to "Tone and conviction".
- The setting is rarely the reason. A plain office, an unfinished space, or a rough area gets blamed far more often than it deserves. Look at what is said and offered before looking at the building.

## Step 2: Get your head right

**Who cares most wins.** In every sales conversation someone gets convinced. Either the seller helps the buyer act, or the buyer convinces the seller that the reason not to act is a good one. The side that cares more about the buyer's result usually carries it. So the thing the buyer needs to feel is not "this product is good". It is "this person wants my result at least as much as I do".

**Commission breath** is his name for the feeling a seller gives off when they are selling for their own payday. Buyers notice. It is the most common hidden cause of a cold streak.

Have the user do this before every call:

1. Remind themselves the person on the other end has a real problem and asked for help.
2. Decide the job is to care enough about their result to help them past their own excuses.
3. Expect the call to go off plan. Buyers bring baggage, often shame about the problem. It is about them, not the seller.
4. Drop the tie between self-worth and close rate. The aim is that the person leaves clearer about what they need, whether or not they buy. Sales rise as a side effect.

Other points to teach:

- **A sale is a coaching conversation** with a set goal and a time limit.
- **Two kinds of seller both work.** One follows the process exactly. The other has rougher technique but obvious care and belief. Belief in the product is a sales skill.
- **"Advanced" means never skipping the basics.** When a seller goes cold, look for a skipped basic before looking for a new tactic. His example: one seller went from no sales to closing about half of his next calls with the same script, after changing only whose agenda he was selling on. That is his story, not a forecast.

## Step 3: Say only three kinds of things

On a sales call the seller says only these:

1. **Questions.** Most of the call. Ask what you would truly need to know to help. Good questions lead the buyer to see for themselves what they need.
2. **Restatements.** Say back what you heard and check it. Pattern: the problem, what they tried, why it fell short, then "did I get that right?" Example: "So bookings are fine in summer, winter is dead, and the two ad agencies you tried didn't change that. Is that it?" Add no facts and no advice. People buy when they feel understood, and this is how they feel it.
3. **Short stories or everyday comparisons.** Only at the pitch. Each one is prepared ahead and changes one belief. Keep two or three ready per point, in case the first does not land.

**Don't teach.** Handing over tactics, fixing their pricing, or explaining your method feels generous. It does not help the buyer and it does not sell. They take notes, hang up, and rarely act. Coaching changes what a person believes through questions. Teaching hands them a to-do list they will not do alone.

**Listen two to one.** Aim for the buyer to talk about twice as much as the seller. That ratio comes from his own companies' call reviews, so treat it as a guide. Buyers doubt what the seller says and believe what they say themselves, so let them say it.

- **Use a gentle instruction in place of a stock opener.** "Tell me about your week" breaks the automatic "fine, thanks".
- **A stray question gets a question back,** until you know which answer fits. See "Ask about the question first" in `parts/reframe-and-questions.md`. A direct question about price still gets a direct answer.
- **If they contradict something they said earlier,** ask with real curiosity what changed. Do not trap them.

**Stay high level.** Whoever asks the questions leads the call. A common slide: a rep has early wins, starts playing consultant, asks in-the-weeds questions, and the buyer starts asking technical questions back. Now the rep is answering and the call has no direction. Keep discovery to the few points tied to the biggest pain and the biggest payoff. In a recording, count who asks more questions in the first half. If it is the buyer, the rep should answer briefly and return with a question.

**Script check.** If the user's script has paragraphs of explanation, it is wrong. It should be mostly questions and restatements, each one leading to the next. Any stretch where the seller talks for minutes straight is where the buyer drifts off.

## Step 4: Run the CLOSER structure

CLOSER is his six-step outline for a sales conversation. Write a few plain questions under each step for the user's own product.

### C: Clarify why they are here

Ask what made them reach out now, what the goal is, and why that matters to them. Ask what life looks like in a year if it works. Nearly every lead took some step toward the business (booked, replied, filled in a form), so asking why they did puts the seller in the receiving seat. Early on, also ask who else is part of the decision. It saves trouble at the end.

**"Just looking for information."** Do not start presenting. Nobody collects information for fun. Ask warmly whether this is research for its own sake or whether something is not working that they would like fixed. Example: "Fair enough. Is something not working that you'd like sorted, or is it more general curiosity?" They name the problem, and the call becomes about that. Said flatly this sounds like mockery, so keep it light. A problem has to be owned before a fix can be offered.

How to word the first twenty seconds is in "Open with promise, proof, plan" in `parts/call-setup-and-opening.md`.

### L: Label the problem

Say the problem back in one sentence and ask them to confirm. Pattern: "You've tried A and B, and the missing piece is C. Have I got that right?" They need to say yes out loud. You cannot solve a problem the person has not agreed they have.

A tighter version from his later lessons: state where they are now, where they want to be, and the obstacle between, then ask "is that right?" No gap, no sale.

### O: Overview their past pain

Ask what they have already tried, for how long, and how it went. Then ask "what else?" until nothing is left. He calls this the pain cycle. Sum it up back to them. Then be kind about it: each attempt was missing a piece, which is why they are here. Do not run down what they tried.

- **Name the missing pillar.** When they describe a past attempt, credit what it had and name the piece it lacked (the pillars are under "S" below). Example: "So you had the ads and the website, but nobody calling the leads back. That's why it stalled." The buyer concludes they were close, which is kinder and more convincing than "the old way was wrong". Only name a piece that was truly missing, and do not call a past choice blameless if it was not.
- **Link likes and dislikes.** Ask what they liked and disliked about each attempt. Later, tie what they liked to the offer and what they disliked to how this differs. Present only features you truly have.
- **Put numbers on it.** Time, money, and effort spent so far, and what each month of leaving it costs.
- **Ask about budget, who else decides, and timing here,** while it feels like fact-finding. Asked after the price, the same questions feel like squeezing.

### S: Sell the vacation

Sell the place they end up, not the trip to get there. The trip is your process: calls, modules, steps. That sounds like work. The place is their result.

1. Ask permission first: "Want to hear how we'd handle that?"
2. Keep it short. About three minutes. (In a later lesson he says under two. Either way, the buyer's pain said back accurately does the selling, not the length.)
3. Pick three pillars: the three things any good fix for this problem needs. His examples: for fitness, training, eating, and accountability. For a business that sells leads, fast, qualified, and exclusive.
4. For each pillar, tell one short everyday comparison instead of listing features. His accountability example compares it to a parent reminding a child to brush their teeth until the habit sticks. Help the user write their own.
5. After each pillar, tie it to the goal they named earlier and check agreement: "Does that seem fair?"
6. No jargon. No list of what is in the box.
7. **Match the shape to who does the work.** If the buyer does the work, alone or with your help, make it look simple: three pillars, with six steps grouped into three. If you do the work for them, show the many real steps, so they think "this is thorough, and I'm glad it isn't me". A long list for something the buyer must carry out themselves overwhelms them.
8. If they hesitate at a pillar's check question, tell the comparison. If they nod, move on.
9. If there are service levels, the destination is the same in each. The levels differ only in how comfortable the trip is.

The aim is agreement on what must happen to solve the problem. The mechanics can wait until they have bought, unless they ask. If they ask, answer plainly.

### E: Explain away concerns

Ask for the sale. Every call. You cannot close what you do not ask for. If the answer is not yes, treat it as a concern to work through together. Open `parts/objections-and-closes.md`.

### R: Reinforce the decision

The sale is not finished at payment. In his view buyers decide in the first two days whether they will stay.

- Send a short personal welcome video that uses their name and says what happens next.
- A handwritten card or a small gift helps.
- Tell them the next step and when, then do exactly that.
- Most businesses go quiet right after taking the money. Do the opposite.
- **Many small, exact promises.** "In 30 minutes you'll get an email with a link." Keep each one. Book the next meeting during this one.
- **Pass the notes down the chain,** booker to closer to onboarding to delivery, so the customer never explains twice. Each person opens by naming who the customer spoke to and what they said. A solo owner rereads their own notes before each call.
- **The buyer is won again** at onboarding, at the first check-in, and each time the work asks something uncomfortable of them. Plan those moments as part of the sale.
- **Bring the head of customer support into a sales meeting** to list everything a new customer receives. Reps leave more convinced.

**A webinar or sales video that is not converting.** Before rebuilding it, phone the people who registered and did not buy. A conversation is often the missing piece, and it can support a bigger first purchase. Call only people who agreed to be contacted. His returns from doing this are his history.

## Don't pitch until you expect a yes

- Stay in the question and restate loop until you believe they will say yes. If you do not feel it yet, there is something you have not found. Keep asking.
- Do not ask for the sale until the problem has been named and agreed.
- The best sign is the buyer asking "so how does it work?"
- If they push for the pitch early, decline kindly and return to questions. Example: "I'd rather not guess. Two more questions and I can tell you if we're even a fit."
- **Get invited to pitch.** After discovery, sum up their situation, their main challenge, and that this is the problem you solve for people like them. Then ask where they would like to go from here. Most ask to be walked through it, so the pitch arrives as something they requested. Example: "So you're at eight staff and the sticking point is quoting speed, which is the thing we fix. Where would you like to go from here?"
- **Price is different.** If a buyer asks what it costs, do not dodge or hide it. Give the honest price or range, say the exact figure depends on what they need, then go back to questions. Holding the pitch is fine. Hiding the price is not.

## When the call is going badly

You can usually tell in the first five to ten minutes: short answers, polite surface talk, or a buyer set on proving nothing will work.

1. **Ask permission to be straight.** "Can I be honest with you?"
2. **Ask a question that hands the problem back to them.** Who really controls the thing that keeps going wrong? Example: "Who decides whether those invoices go out on Friday, your clients or you?"
3. **Then reassure.** You are not saying it to sting. You are saying it because you want this time to work.

For a buyer arguing that nothing can work, state their own position back plainly and ask if it is right: "It sounds like you've decided this can't work for you. Have I read that right?" Many will argue the other way. Only say it if it truly is what you are hearing. If they agree, accept that and end the call kindly.

Do this early. Hard truths raised early do not come back as objections at the end. Once a buyer drops the polite answers and says what is really going on, most of the work is done, and you are on the same side of the table.

**Right or rich.** In a tense moment (a rude remark, a mess made during the appointment, a side point the buyer has plainly wrong) the seller can win the argument or win the sale, rarely both. Before reacting, ask: "Does correcting this help them decide?" If not, let it pass, finish the sale, and deal with the rest after. Example: a homeowner's child draws on the estimator's folder mid-quote. He laughs it off and finishes the paperwork. This is about ego only. Never let a false belief stand if the buyer is relying on it to decide.

## Anxious buyers

When times are uncertain, people arrive already tense. They start below neutral, and what they want first is to feel better.

- Spend the opening of the call just caring. Ask about them. Be warm. His rough guide was the first 15 minutes.
- People remember how the early part of the call felt and decide a lot from it.
- Hope has to be real. It comes from the seller having decided to do whatever it takes for their customers, and from true results. Do not promise that things will be fine.
- Going straight to the pitch with a worried person is the mistake.
- If the format is new to them (phone instead of a visit), give one short true reason and move on. Do not apologize for it. Example: "We moved first chats to the phone last year because people found it easier. So, what made you get in touch?"

## Set honest expectations

**Selling hot** is his name for promising so much in the sale that most customers cannot reach it. The result: people who get good outcomes still feel let down, complain, and leave.

1. Sell with the typical result, not the best cases. Say out loud that typical means about half do worse.
2. Better still, in his view: describe what the lower quarter of customers get, so nearly everyone beats what they were told.
3. Sell the lasting change and the habits, not the fast win. Stretch the buyer's time frame during the call.
4. Say what happens next, then do exactly that. Each kept promise raises trust.
5. **When the result depends on the customer** (coaching, fitness, training), do not promise the outcome. You do not control their half. What you can stand behind, if it is true, is being their best shot at it.
6. Owners see every flaw in their product. That is normal. The product will not be perfect. Check that your intentions are, fix what can be fixed, and do the work so "you are better off with us" is a true statement.
7. If the product does not fit this buyer's problem, the honest move is to say so and not sell it.

## The damaging admission

Trust is the real thing being decided. (To prove a claim live instead of stating it, see "Show it working" in `parts/trust-and-payment.md`.) A buyer who fully believed the promise would buy. A damaging admission is openly stating a true weakness, cost, or effort needed.

- **Order matters.** What comes after "but" is what sticks. Put the downside first and the benefit second. When buyers want the result but doubt it is real, open with the true downsides and who it will not suit, before any benefit. Example: "It's two evenings a week for four months and the first month is dull, but people who finish stop dreading their monthly numbers."
- The more real the admission, the more the benefit is believed. Use things the buyer will find out anyway.
- **Imperfect reviews help.** A large pile of mostly good reviews is more believable than a handful of perfect ones. Do not hide that some customers were unhappy.
- **Warning-label version:** mention a real side effect of success as a caution. Only use one that truly happens to customers.
- Admissions must be true, and so must the benefit. An invented flaw used as a trick is a lie.
- This also works in ad and page copy, just before asking people to act.
- Referred buyers arrive already trusting you. Do not over-talk them.

## Tone and conviction

The same script gets different results in different mouths. A comedian's jokes read out by someone else are not funny.

- **Delivery has two parts:** tone (pitch, speed, energy) and emphasis (which word is stressed and where the pauses fall). Stressing a different word changes what a sentence claims. Have the user try it on one line of their script.
- **One tool to start with:** slow down and lower the voice for the part that matters.
- **After a question, stop talking.** Wait for the answer.
- **Lift toward curiosity on questions.** "What are your main concerns?" with a rising, interested tone invites an answer. A falling tone sounds like a challenge. A cheerful voice leaves room to recover from a concern. A flat one does not.
- **Physical cues.** Say a curious "huh" before replying, which sets the tone and buys two seconds. Smile, and keep a mirror by the phone, because tone follows posture. Keep a note in view: "the person comes first".
- **Aim to understand, not to win.** A sale closes when the buyer feels right, not when the seller is right. An upset buyer calms when the seller agrees the concern is reasonable, not when it is played down. Be the guide, not the hero of the call.
- **A light tease for an awkward moment.** When a buyer contradicts what they said earlier, say it in a warm, joking voice, let them laugh, then drop the joke and ask what is really going on. Example: "Hold on, ten minutes ago you had three evenings free. Where did my evenings go? ... Seriously though, what changed?" It only works after real rapport. Never use humour to belittle. If unsure, skip the joke and just ask.
- Sound like you want a yes. Keep it light and on their side: "let's find a way to make this work."
- **Belief fixes tone faster than drills.** He describes a sale as a transfer of belief. You cannot pass on what you do not hold.
- Belief is a scale, not yes or no. Tests: would you put your own money on it? Would you sell it to your own family?
- **Ways to build it:** read true customer results before a block of calls. Learn the buyer's problem deeply, so you know whether the product fits. Fix the product where it falls short.
- If there are no real success stories, the answer is to fix the product or sell something else. It is not to act more confident.
- Do not quote figures like "words are only a small percent of communication". Those numbers are loose. "Delivery matters a lot" is enough.

## Count sales per lead

Close rate alone can mislead. An easier first step can mean more total sales even if each conversation converts worse.

- Count: of 100 leads, how many have a conversation, and how many of those buy. Multiply the two.
- His example: selling in person closed a higher share of conversations, but selling by phone got about twice as many leads into a conversation, so phone produced more sales overall. His numbers, not a forecast.
- If the user's close rate fell after a change, check whether sales per 100 leads rose or fell before undoing it.
- A good sales conversation also raises what the business can afford to pay for a lead. Send that math to `hormozi-money`.

## Review your own calls

- Record calls, where the law and the buyer allow it (see Guardrails).
- Study the best calls most. Re-watch calls from days when it went well and look for what was different: pauses, pace, how sure you sounded. The goal is to bring back good days on purpose.
- New sellers with no good recordings yet should watch someone else's best calls.
- In each recording, find four moments: where the problem was named, where past attempts were covered, where the sale was asked for, and how concerns were handled. A missing moment is the fix.
- Mark every stretch where the seller talked for more than a minute.
- **Do first, then read.** Take calls before buying sales books or courses. Then look for help with the specific problem the calls showed.

## Follow up

- Total sales come from two things: how well you close and how much you do. Faster follow-up and more follow-ups make up for a lower close rate.
- Belief drives follow-up. His test: picture telling your past self about something you now know worked out well. If your past self said no, how many times would you go back, and how would you sound? Use that energy only when the product truly fits the person.
- **Rejection is a number, not an insult.** If the plan needs 200 conversations at one sale in two, then 100 people will say no. That is the plan working.
- A clear "no" or "please stop contacting me" ends follow-up for that person.

## What to hand back

1. A pipeline check: which of the five Ps is weakest, or "delivery" if all five hold.
2. A CLOSER outline for their product: three to five questions under C, L, and O, written in their voice.
3. Three pillars with one short comparison each.
4. One honest expectation line (the typical result) and one damaging admission.
5. A call review list: the four moments to find in a recording.
6. A follow-up plan: how soon, how many times, and when to stop.

## Mistakes to call out

- Teaching or giving advice on the call.
- Long talk about features, the company, or the process.
- Pitching before the buyer has named and agreed the problem.
- Selling for your own number. Buyers feel it.
- Saving hard truths for the end.
- Promising best-case results.
- Hiding downsides, or putting the downside last.
- Never asking for the sale.
- Blaming the script when the issue is delivery or belief.
- Going quiet after payment.
- Taking each "no" personally.
- The seller talking more than the buyer.
- Playing consultant with in-the-weeds questions, then answering the buyer's technical questions for the rest of the call.
- Presenting to someone who "just wants information" before they have named a problem.
- A long step list for work the buyer must do themselves.
- Winning a side argument and losing the sale.

## Guardrails

- Every claim must be true. Results quoted must be real and typical results must be labeled as typical. Never promise an outcome that depends on the buyer's effort.
- The buyer must hear the price and what they get, clearly, before they pay. Never dodge a direct price question.
- Caring enough to challenge is not permission to pressure. No shaming, no wearing people down, no keeping someone on a call who wants to leave. The buyer has the right to say no, and a clear no is respected.
- Buyers in distress or who plainly cannot afford it should not be pushed. Help them find a cheaper route or part kindly.
- Recording a call may need the other person's consent, and the rules differ by place. Tell people the call is recorded and check local law.
- Health, income, and financial claims are regulated in many places. Have a lawyer check them. This is not legal or financial advice.
- Phoning people who registered for something is covered by consent and do-not-call rules that differ by place. Check local law.
- His numbers and stories are his history. Use them as examples only.

---

# FILE: parts/sales-drills-and-manager-day.md

# Sales Drills and the Manager's Day: the daily kickoff, practice methods, feedback, and cloning the best rep

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales training and sales management (logged in SOURCES.md).

This part holds his later detail on how a sales team practises and how its manager spends the day: the manager's fixed blocks, the daily kickoff with one script block per weekday, a memorising drill, training staff with "when this, then that" rules, feedback a rep can act on at once, copying what the top rep does, and a team handbook. The base habits are in "3. Huddles and one-on-ones" and "4. Daily drills" in `parts/sales-team.md`. Coaching, standards, and the numbers are in `parts/sales-management.md`. Where the later teaching differs, the section says when to use which.

## Ask first

1. What does the sales manager's calendar hold on a normal day?
2. When is the team meeting, and what happens in it?
3. Which part of the call was last practised, and when?
4. What were the last three pieces of feedback given to a rep? Exact words.
5. What share of sales comes from the top rep, and is what they do written down?
6. Do staff outside the sales team (servers, technicians, front desk) offer add-ons?

**No team yet?** A solo owner can still use the weekday rotation, the black-out drill, and the camera test on their own recordings. Skip the rest until there is someone to manage.

## The manager's day

A sales manager's calendar is mostly fixed blocks.

| Block | What happens |
|---|---|
| **Morning data check** | Yesterday's results and today's bookings. Strip out test and fake bookings. Check lead quality, and send marketing a short daily note on it, good or bad. |
| **Kickoff prep** | Listen to calls to find one behaviour worth praising. |
| **The kickoff** | See "The daily kickoff" below. |
| **The other team's huddle** | The setter manager sits in with closers, and the reverse, to hear how the hand-off is going. A setter books the sales call. A closer runs it. |
| **Interviews** | A normal daily block, not a special event. |
| **Pipeline inspection** | About 30 minutes. Open single deals and read the real messages. Ask: what happened, when was the last contact, what is next? |
| **Live listening** | Used mainly to catch people doing it right. Post the praise at once and name the move. |
| **Office hours** | Open time for anyone who wants extra practice. |
| **End of day** | Read each rep's report. Check that notes and outcomes are logged. |

**What to hunt for in the pipeline:** forgotten leads, missed call-backs, referrals nobody worked, no-shows with no follow-up, and deals with no owner. The rep's side of this is in `parts/pipeline-and-follow-up.md`.

This fills in "The manager's job" in `parts/sales-management.md`, which says a manager trains and motivates and that a weekly chat about open deals is not management. Listening to live calls needs consent in many places. Tell reps and buyers.

## The daily kickoff

**When.** At the slowest calling hour. Never in the hours when buyers answer most.

**One block per weekday, for good:**

| Day | Block |
|---|---|
| 1 | The opening |
| 2 | Discovery questions |
| 3 | Presenting the offer |
| 4 | Closing, concerns, and looping back to the ask |
| 5 | Hot topic: whatever the team is weakest at now, plus a short pipeline review |

A part left out for a few weeks gets sloppy. Good results never excuse missing practice.

**Order of the meeting:**

1. **Shout-outs, teammate to teammate.** Under five minutes. Name the exact move so others can copy it. "She got to urgency by asking permission to be blunt" teaches. "She had a great day" does not.
2. **One customer result.**
3. **The day's script block.**
4. **Role-play on the single biggest issue.** The manager shows the fix first. Method: "Stop, show, redo" in `parts/sales-management.md`.

**Hot-topic day:** drill the week's sticking point, or the manager plays the buyer and calls on reps at random.

**Monthly:** a 30-minute full-team meeting. Wins and the top three. When giving the top award or a promotion, say exactly what the person did to earn it.

**Two ways a role-play gets wasted:** the rep just recites, or the manager lets the whole thing run and gives notes at the end. Weekly rhythm: role-play daily, plus a one-to-one on recordings aimed at one specific thing. Sticking to the script ranks first in any drill.

**When to use which.** "4. Daily drills" in `parts/sales-team.md` gives a daily hour of reading the script, drilling concerns, and reviewing a recording, and says to practise one part a day. He says he once drilled a single part for months. His later view is that every part gets its own fixed weekday. Use the fixed rotation as the standing calendar. Stay on one part for a week or two only when one number is clearly the gap, as step 7 of "Stop, show, redo" allows.

**For a business that coaches other companies:** a daily morning group drill for clients' staff can be sold as an add-on, and gives clients a reason to stay. Use words the client's staff are comfortable with inside the training. With buyers, a sales call is still called a sales call.

## The black-out drill

A way to learn a script word for word. Use it before role-play, so practice time goes on delivery and listening, not on remembering.

1. Print two copies: a clean one to check against, and a working copy.
2. Read the working copy aloud, start to finish, every word clearly.
3. Cross out one word with a marker.
4. Read the whole thing aloud again, filling the gap from memory.
5. Cross out another word. Read again.
6. Keep going until the page is fully crossed out and the rep is reciting.
7. Check against the clean copy.

One word at a time only suits a short piece, such as an opener. A full script would need hundreds of read-throughs. For anything longer, work one block at a time and cross out a phrase or a line on each pass. Only do this with a script that is proven. "1. The script" in `parts/sales-team.md` says which parts must be word for word.

## Feedback a camera could record

"Be more confident" and "more energy" teach nothing, because a rep cannot do a trait. Vague trait words are a main reason training takes so long.

**The test:** could a camera record whether they did it?

Turn each vague note into one of five voice controls (volume, speed, clear articulation, pauses, pitch), a body cue, or exact words to say.

| Vague note | Say this |
|---|---|
| "Be more confident" | "Speak louder. Shoulders back." |
| "You sound nervous" | "Slow down and finish each word." |
| "You sound pushy" | "Slower and quieter when you say the price. Then pause." If they talked past a no, say that instead: "They said no at minute 20. Stop there." |
| "Build more rapport" | "Use their name twice. Repeat their main problem back in their words." |

People watching will then call the result confidence or energy.

The same language evens out results between reps, and between one rep's good and bad weeks. A "hot" week is these behaviours done well. See "Consistency is a skill" in `parts/sales-team.md`.

Ask the manager: "Take your last three pieces of feedback. Could the rep act on each one in the next ten minutes?"

This sharpens "The coaching hour" in `parts/sales-management.md`: still only one or two changes per session, now worded so they can be seen.

## When-then rules

For getting staff to offer add-ons or take a set action. Turn each wanted behaviour into a rule with a trigger and an action. Teach four or five, no more.

**Example set for a restaurant:**

1. When a table sits: ask if it is their first visit, and place a marker.
2. Before drinks: describe the one special and ask if they would like it.
3. After each main is ordered: ask one add-on question.
4. When the bill comes: ask every table for an honest review, in the same words. First-timers also get a come-back card, whether or not they leave one.

**How to train it:**

- Drill one rule a day in the pre-shift meeting. Each person takes a turn, five to ten repetitions.
- Correct the instant someone slips, and have them repeat it.
- Keep the add-on to one extra phrase per exchange.
- A written script handed over without drilling does not work.

**Sell it to staff in their own terms.** Where staff are tipped, a bigger bill often means a bigger tip. Do not promise an amount. A back-room board with a small prize or first pick of shifts keeps it going.

**For a technician on site:** "Now this is done, would you like me to take a look at X?" Offer it only when the technician has seen a real reason to look, and never invent a fault. Track the share of visits that add a second job.

One ask, and a no is accepted. A line such as "most people have it with X" may only be used when it is true. The wording is in "Add-ons, said honestly" in `parts/objections-and-closes.md`.

## Cloning the star rep

One rep closing half the sales is a risk. The star often ignores the process, the others shrink beside them, and the result cannot be copied.

**To clone them:**

1. Check the star's sales hold up: refunds, complaints, and whether every claim they make is true. Do not copy a rep who wins by overselling.
2. Watch the star's calls.
3. Write down their exact words and actions, in much finer detail than the current script has.
4. Make that the script.
5. Train far more often, with instant feedback.

He would choose a team of solid performers on a strong process over one star with none. A star who will not follow the process is a culture problem to deal with, however good the numbers. "Standards and improvement plans" in `parts/sales-management.md` already says the rules apply to the top seller. Any step that affects someone's job needs the care in the guardrails.

Ask: "If your top rep left tomorrow, what share of sales goes with them, and is what they do written down?"

## The team handbook

Keep a written handbook of how the team sells and behaves. Add true team stories, each standing for one behaviour. Example: the rep who asked for the leads nobody wanted and treated them as free practice. When a good rep leaves, find out why and write the lesson in.

## What to hand back

1. A day calendar for the sales manager, block by block.
2. The weekday rotation and the kickoff agenda, with the meeting time.
3. The user's last three pieces of feedback, rewritten so a camera could record them.
4. Four or five when-then rules for the user's staff, and the pre-shift drill plan.
5. A cloning plan: which calls to watch, and who writes the detailed script.
6. Two or three true stories to start the handbook.
7. A list of what needs a legal check: call monitoring, recording, staff prizes and tips.

## Mistakes to call out

- A manager whose day has no fixed blocks.
- The team meeting in prime calling hours.
- Practising only the part the team already likes.
- Skipping practice in a good month.
- Praise with no named behaviour.
- Feedback in trait words: confident, energetic, natural.
- Role-play before the script is memorised.
- Pipeline review as a group chat, with no deal ever opened.
- Marketing never hearing about lead quality.
- Handing staff an add-on script and never drilling it.
- Ten add-on rules at once.
- Relying on one star and calling it a strong team.
- A top rep excused from the process.

## Guardrails

- **Monitoring and recording** live calls needs consent in many places. Tell reps in writing and tell buyers. Check local law.
- **Add-ons must be honest.** One ask, true claims, and a no is accepted. Never coach staff to imply something is included, required, or popular when it is not.
- **Reviews.** Ask every customer the same way. Do not ask only happy ones, and do not reward a review unless that is allowed and disclosed.
- **Staff prizes, tips, and shift perks** can have wage and tax rules. Apply them evenly and have them checked.
- **Praise in public, correct with care.** Random call-ons in a drill should teach, not shame.
- **Dealing with a top rep** who will not follow the process is an employment matter. Use the published standards, keep records, and get advice before acting.
- **Stories in the handbook** must be true, and about a named person only with their agreement.
- **His numbers are his history.** Block lengths, repetition counts, and meeting lengths are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/sales-hiring-and-training.md

# Sales Hiring and Training: first hires, the hiring funnel, bootcamp, ramp gates, and the career path

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on building and training sales teams (logged in SOURCES.md).

This part holds his later, more detailed teaching on bringing salespeople in and up: what to prove before hiring, which role to hire first, what each hiring stage tests, a two-week setter bootcamp, opening a new rep's calendar in gates, promoting closers from inside, and a finer career path. A setter is the person who books the sales call. A closer runs it. The earlier teaching is in `parts/sales-team-system.md` ("Selecting vs training", "Four interview tests", "The promotion ladder", "The first two weeks"). Where the two differ, each section below says when to use which. Pay is in `parts/sales-pay.md`.

Most of this comes from how he runs a large outbound phone team. Hours, monitoring, and firing rules are his own practice in his own country. Take the pattern and fit it to the user's size and local law.

## Ask first

1. Has the owner sold this offer with this script enough times to know it works?
2. Are there more leads than the owner can handle, or too few?
3. How many people can you afford to hire and train at once?
4. What does a new rep do on days 1 to 14 today?
5. What must a new rep prove before getting a full calendar or the best leads?
6. Where do your closers come from: outside hires or your own setters?

## Before the first hire

**Never two news.** Do not put a new person on a new process. The owner proves the script first by selling with it. Then if a hire struggles, the cause is the person or the training, not an untested script.

**Hire in a group if cash allows.** Training five people takes about the same hours as training one. It also gives a cleaner reading. If two of five succeed, the process can work, and you look at what the other three lacked. If all five fail, look first at the process, the leads, and the training, not the people. Five is still a small group, so treat it as a strong hint, not proof. Take on only as many as you can pay through training, and never hire people you already plan to drop without telling them how selection works.

**One person and no money?** Do not hire yet. Sell it yourself until the profit covers a wage.

**Which role first.**

- Too few conversations: hire setters and keep closing yourself.
- More conversations than you can take: hire closers.

**The three Ps (an experience filter).** Has the candidate sold:

1. To this kind of **prospect**?
2. With this kind of **process**? Same number of calls per sale, similar deal volume, similar lead warmth (referrals at one end, cold calls at the other).
3. This kind of **product**?

Look for two of three. If only one, make it the prospect. He also likes to see about a year of selling of any kind.

With remote reps, stagger shifts so more hours of the day are covered.

**How this fits the earlier teaching.** "Selecting vs training" says to look in jobs with the same kind and length of sale. The three Ps is a sharper form of that. "Group interviews and the smallest skill gap" says a resume predicts little for short, scripted sales. Both hold: use the three Ps when the sale is long or complex, or when hiring a closer from outside. Use traits and a group interview for short-cycle, entry-level seats.

## The hiring funnel

Five stages. Each was added to fix a problem he hit.

1. **Application page.** Written like a sales letter, not a job form. It covers where the company is going, who the job suits, what is offered and expected, how pay works, and the hard parts stated truthfully. A short video sits at the top. Applicants send a one-minute video of themselves. That shows how they come across and filters out low effort. Offer another format to anyone who cannot do video, and score the answer, not looks or accent.
2. **Group first call,** run by the sales team. State the hours and workload bluntly so people who will not like it leave now. Give an honest time frame to promotion. Show a real top performer's calendar, and a typical rep's beside it. If you mention earnings, give what a typical rep makes and how many reach the top figure. Then go round: background, and "why here?" Interrupt with a follow-up to see how each person thinks on their feet. One-to-one first calls were his bottleneck.
3. **Skills call.** Send the script ahead. Treat the call as their first coaching session: stop them often, give a correction, and watch the second attempt. Arriving late or unprepared ends it for him. Allow for a real emergency or a disability.
4. **Culture call,** run by a different person. This person gives the full picture of the hard days and offers frank feedback on the spot. Someone who reacts badly to feedback on their best-behaviour day will react worse later.
5. **Offer plus pre-work.** Send material to study before day one. Day one shows who did it. Required study is usually work, so expect to pay for it, or keep it short and optional. Check local wage law.

**Traits read at every stage:** how fast they apply feedback, whether they prepare and follow up, and low ego.

How this fits "Four interview tests": those four tests (speed of reply, sounds sharp, listens, coachable) are what to look for. The funnel is where to look for them when hiring in volume. A small business hiring one rep can run the four tests in a single interview.

## The setter bootcamp

His two-week start for a group of new setters. The closer version, built on listening to recordings, is "The first two weeks" in `parts/sales-team-system.md`. Use that one for a closer joining a team that has good recordings. Use this one for a group of setters learning a script from scratch. Do not have anyone memorise a script that is not yet proven.

**Keep the new group apart from the sales floor** at first. Otherwise they collect a different tip from every veteran.

**Week one: one script block a day.** These are seven training days, not seven days in a row.

| Day | Focus |
|---|---|
| 1 | Sell the process before teaching it: values, the career path, the gates ahead |
| 2 | The opening and early brush-offs |
| 3 | Discovery questions. The heaviest day. |
| 4 | The pitch and the booking |
| 5 | The whole script against a partner who now pushes back |
| 6 | First real dials, with the manager listening, a small number of low-graded leads, and the contact rules taught first |
| 7 | Pass-or-fail script test: sticking to the script, tone, recaps, the five most common concerns |

**Week two:** phone time, shadowing, and recording review, with one fix per session.

**Every day:**

- Read the whole script aloud many times until the words need no thought. His number is 25. His example.
- Three short check-ins with the manager.

**Role-play steps:** say what will be practised and why, the manager shows it, the rep copies, one correction and a repeat, then a recap. Start with an easy partner who gives simple answers. Add pushback later. For speed rounds, pass the script round the group one line at a time.

**Alone:** use "The black-out drill" in `parts/sales-drills-and-manager-day.md`.

**Day 8 feedback.** Ask each new rep privately what the training should start, stop, and keep. When three people say the same thing, change the playbook.

His long training days are his practice. Set hours that fit local working-time rules.

## Ramp gates

Letting an eager new setter dial freely is the costly choice. Many bookings that never show clog the closers' calendars and burn leads. So volume opens in gates, each tied to a quality number.

**For a new setter:**

1. **Gate 1, conversation quality.** Cap the number of live connects per day. Hold the cap until those connects turn into a steady share of real conversations and bookings for a week.
2. **Gate 2, show rate.** Cap bookings per day until the share that turn up passes a set level.
3. **Both cleared:** full dialling time. Announce each cleared gate to the team.

**For a new closer,** gate by lead quality: first only calls they booked themselves, then the weakest outbound leads, then better ones, then inbound. Each step needs set show, offer, and closing rates. ("Offer rate" is explained in "The five numbers" in `parts/sales-management.md`.)

Ask: "What two quality numbers must a new rep prove before getting full volume?" Publish the gates on day one.

His caps and rates fit his outbound team only. Use the pattern and set the numbers from the user's own steady reps. This extends "After" in "The first two weeks", which has one gate (a minimum closing rate).

## Setters first, closers from inside

**His current practice for a large team:** recruit only setters, and promote every closer from inside, even people who closed elsewhere. He reports faster closer ramp, longer stays, and fewer wasted leads. Turnover moves to the low-cost setter seat in the first couple of months.

**What "eligible" means.** Every minimum held for a full quarter: dialling time, bookings that went on to close, show rate, complete notes and pipeline updates with nobody chasing, and no repeated rule breaches.

**Self-sets, the bridge.** An eligible setter may book one call a day for themselves and close it. They learn closing on a lead they made, so the company risks no bought leads. They must keep hitting every setter number while doing it. That shows both desire and a solid base.

**Then:** a short closer camp, and the lead-quality gates in "Ramp gates".

**When to use which.** Earlier teaching in this skill says to hire experienced sellers from similar sales, and to hire past customers who believe. Those still fit a small team that needs a closer now and has no setters to promote, or a long, complex sale. Setters-only fits once there is a steady intake of setters and enough volume to wait a quarter for the first promotions. Either way, promotion runs on the published numbers and nothing else, as "The promotion ladder" says.

## Career path: small steps and better leads

Four additions to "The promotion ladder" in `parts/sales-team-system.md`.

1. **Many small steps.** Cut the total raise into many milestones. Put quick ones early and widen the gaps later. Not every step needs money. Each needs something the rep would be proud to tell family about.
2. **Better leads as the reward.** In sales the strongest non-cash perk is lead quality. Sort leads into tiers. New reps start on the lowest. The manager re-deals tiers each month on results, so people move down as well as up. Scoring leads is in "Best leads to best closers" in `parts/between-calls.md`.
3. **Volume, not tenure.** Set rungs on lifetime deals closed, so a fast rep climbs faster. His example counts are 100, 300, and 500.
4. **Show what is past closer.** Managing, larger offers, owning the process. Keep one very high top rung visible. Few reach it. It still draws ambitious people.

**When to use which.** The ladder's earlier rule spaces rungs about two months apart so nobody goes long without progress. Volume-based rungs replace the calendar with a deal count. Use time-spaced rungs for setter seats and small teams, where counts are low and uneven. Use deal counts for closers with steady volume. Check that an average rep still reaches a step every couple of months, or add a small step in between.

Pair any lead-tier or deal-count rule with sales that stick. Refunds and cancellations come off the count.

## Short-sale training

For a sale that takes about two minutes at a door or a counter.

- **The script is small:** an opener, about four questions, a closing question, and answers to the usual pushbacks (wants to think, needs to ask a partner, no card with them).
- **Drill the opener in the real setting.** The first few seconds decide most of these sales. Repeat it until it comes out right every time. Then role-play the pushbacks.
- **Know your number.** Strong reps know how many contacts they need per sale and move quickly to the next one. See "Price one unit of effort" in `parts/sales-pay.md`.
- **Never sell alone.** While the owner is the best seller, a trainee always shadows. Every hour then sells and trains at once.
- **The first to out-sell the owner becomes lead trainer** and earns a little extra per sale for carrying a shadow.
- **One breath.** If reps cannot say the offer quickly, cut options until they can.

The train-by-showing method is in "Train with document, demonstrate, duplicate" in `hormozi-scale`. Door selling often has local rules such as permits and cooling-off periods. Check them first. Say who you are and what you sell at the start, respect "no soliciting" signs, and leave when asked.

## Owner closes, reps book

Use when the owner converts far better than the reps and volume is low, around a sale or two a week.

1. Put the reps' real messages and calls beside the owner's. Have reps copy the owner exactly.
2. If the gap stays, make the reps setters for now. The owner closes. Reps still earn commission on what closes.
3. While getting conversations is the limit, check in twice a day. Morning: planned contacts, which leads, what research. End of day: how the talks went and what is open.

Moving someone from closer to setter changes their job and pay. Agree it with them and check their contract first.

What it does: more sales from the same leads, the owner stays close enough to write the process down, and an empty calendar shows at once that outreach slipped.

This is temporary. It ends when reps have been trained to close. "Build it for the average rep" in `parts/sales-team.md` is still the aim.

## What to hand back

1. A go or no-go on hiring: is the script proven, and which role comes first.
2. A three-Ps scorecard for candidates, or the trait list for entry seats.
3. A hiring funnel sized to the business, with what each stage tests.
4. A day-by-day bootcamp calendar and the day 7 test.
5. Ramp gates: the two quality numbers, the caps, and the level that opens each gate.
6. The definition of "eligible" for promotion and the self-set rule.
7. A career path with small steps, lead tiers, and what counts toward each rung.
8. A list of what needs a legal check: hiring tests, working hours, monitoring, trials, demotions, pay terms.

## Mistakes to call out

- A new hire on an unproven script.
- Hiring one rep, watching them fail, and not knowing whether it was the person or the process.
- Hiring closers when there are too few conversations to give them.
- A job page that hides the hard parts.
- One-to-one first interviews that cap how many people can be seen.
- Mixing new reps with the floor on day one.
- Memorising a script nobody has proven.
- Full dialling time for a setter whose bookings do not show.
- Handing bought leads to a closer who has not passed the earlier gates.
- Promotion rules that change after the rep hits the number.
- Rungs based on time served when volume would be fairer, or deal counts so far apart that nobody sees progress.
- Lead tiers with no refund check.
- The owner selling alone with nobody watching.
- Treating "owner closes, reps book" as permanent.

## Guardrails

- **Hiring tests** must be about the job and the same for every candidate. That covers video applications, group calls, and culture calls. Never judge on anything the law protects. Check local hiring law.
- **Be truthful with candidates.** State real hours, real pay, and a real time frame to promotion. Never sell the job on the best rep's income. Misleading earnings claims can break the law.
- **Working hours and training days** fall under working-time and wage rules. Training time is usually paid time. Check locally.
- **Trials, gates, demotions, and letting people go** are governed by employment law. Publish the rules on day one, apply them evenly, and get advice before acting.
- **Promotion rules stay fixed.** Once a number is published, a rep who hits it gets what was promised.
- **Recording and monitoring calls** needs consent in many places. Tell reps and buyers.
- **Cold contact and door selling are regulated.** Consent, calling hours, do-not-call lists, permits, and cooling-off periods differ by place.
- **Reward sales that stick.** Count refunds and cancellations against rungs and lead tiers.
- **His numbers are his history.** Read counts, caps, show rates, deal counts, and time to promotion are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/sales-management.md

# Sales Management: coaching, standards, belief, and reading the numbers

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on managing sales teams and fixing sales results (logged in SOURCES.md).

This part is for whoever manages the people who sell. It covers the one-hour coaching session, the meeting rhythm, standards and improvement plans, routines that keep belief up, and how to diagnose a team from five numbers, putting sales and advertising under one owner, and rolling out a new sales process. The base habits are in `parts/sales-team.md`. Roles, hiring, and onboarding are in `parts/sales-team-system.md`. General management belongs to `hormozi-team`.

## Ask first

1. Who manages the sales team today? Is it the owner, or the best closer?
2. What happens in a normal one-to-one with a rep?
3. What are the five numbers for the last month: show rate, offer rate, closing rate, share of cash collected up front, units sold? (Explained below.)
4. How many sales calls can a rep take in a day, and how many do they get?
5. When did the team last hear a customer's result first-hand?
6. What happens today when a rep is below target?

## The manager's job

A sales manager does two things: trains and motivates. One weekly chat about open deals is not management.

- **Rarely the best closer.** Closing and managing are different skills. Look for someone steady and generous, without big mood swings, who does everything they ask of others.
- **The owner as manager** is a common problem when the owner is the best seller. A sign of it is reps leaving quickly.
- **Best route to a team,** in his view: hire a manager who has built one before. Next best: the owner learns to sell the product, trains the next person, then learns to manage.
- **A who problem.** If the same problem keeps coming back in the same team under the same person for several quarters, changing the method will not fix it. The person leading it is the thing to change.
- **Vetting a sales leader.** Ask what data they would collect and how they would fix each of the five numbers. Vague answers mean shallow thinking. A good sign is someone who talks about building people up and names the measures, in order, tying each to revenue.
- **One leader before ten reps.** Hire the person who can hire and train ten, not the ten. Take time over the choice: when a poor leader is removed, the people they brought in often have to be replaced too. The traits to look for are in "The profile of a sales leader" in `parts/sales-team-system.md`.
- **Handing over is not walking away.** When a founder hands off sales and the numbers fall, the founder left too early. Stay beside the team with a checklist until the numbers hold.

## The coaching hour

One hour per rep. His split:

1. **About 30 minutes: listen.** Play one or two of their calls, sped up, and take notes.
2. **About 5 minutes: feed back.** Give only the one or two changes that would help most. There may be many. Pick the top. His picture is a golf lesson: one tip and many swings beats ten tips.
3. **About 25 minutes: role-play** those changes over and over. Use spare time to drill the common concerns.
4. **Next day:** listen for whether they did it. If yes, praise it and add the next thing.

**Keep a log.** One page per rep with dated notes of what you asked them to work on. Next session: did they do it, and did it win more sales? Send the key points in writing after each session.

**Red flag in reviews.** A rep who keeps asking "any questions for me?" has left the script and is inviting reasons not to buy. Coach them back to the closing question.

**One decision.** Help each rep boil the call down to the single question the buyer must answer by the end. Example for a business service: "The only thing to decide is whether you'll be better off with us, after our fee, than without us." The answer must be allowed to be no.

**Stop, show, redo.** How to run the role-play, from his later lessons:

1. Set the frame: nobody is perfect, the manager slips too, and being stopped thirty times in one run is what a good session looks like.
2. Name the one skill before starting.
3. Correct at once, not at the end. Late feedback teaches slowly.
4. While it is going well, say so live: a nod, or "good, keep going".
5. On a miss: pause, show the right way, have them redo it.
6. Once right, repeat it several times in a row so it sticks. He says five or six here and three elsewhere. Use three as the minimum.
7. Stay on one skill for a week or two if it needs it.

The manager's real work happens before the session: listen to recordings, list everything wrong, then pick the single fix that would lift this rep most.

**Train back to front.** Teach the end of the sale first: taking payment, then asking for it, then the rest. The steps nearest the money get the most practice.

**Record the streaks.** When a rep is selling well, those recordings become that rep's own training material for the next cold spell.

## Meeting rhythm

| Who | What | How often |
|---|---|---|
| Trainee, or anyone on an improvement plan | Check-in with the manager | Once or twice a day |
| Full rep | The coaching hour | Weekly. Every two weeks after a long strong run. |
| Team | Morning huddle that is a training drill | Daily. Required for trainees and anyone on a plan. |
| Team | Short end-of-day check-in: how is everyone, tidy the open deals | Daily |
| Team | Team meeting | Weekly and monthly |

A daily wrap-up that shows one good moment from a teammate's call spreads what works. The drill itself is in "4. Daily drills" in `parts/sales-team.md`. His version is about 25 minutes reading the script aloud with the right tone, 5 minutes on common concerns, and 30 minutes listening to one call as a group.

**Watch the tape with the service team.** Once a week, sales and the people who serve customers watch two recordings together: one sales call and one onboarding call (the first call after purchase). It needs customer calls recorded in every department, with consent. Many sellers have never seen what happens after payment. What it does:

- Sellers gain product knowledge and belief.
- The service team sees where customers' expectations came from and can ask for different wording.
- The service team hears what buyers keep asking for and may be able to add it cheaply.
- Fewer buyers back out right after paying.

Pair it with a live introduction at the sale: the seller brings in the service person by name and states the customer's goal in front of both. Then one rule at every contact: the customer knows when the next contact is and with whom, and that person has the notes. The handoff itself is in "Sales-to-service handoff" in `hormozi-money`.

## Standards and improvement plans

**Management is what you tolerate.** In his words, more or less: the manager who puts up with the most has the weakest team. Low bars pull people down to them.

**Set the rules plainly.** His examples: attend the training drill, be on time for every call, tidy your open deals daily, put call notes in the system. The rules apply to the top seller too.

**The improvement plan (his rule).**

1. Below target for two weeks: the rep goes on a plan. That means returning to trainee-level coaching, once or twice a day.
2. No improvement after two more weeks: they are let go.
3. Tell every rep this on the day they are hired, so nobody is surprised.

**Half a calendar (his later version).** A rep below target gets half the usual number of calls. Still below after a week or two, they leave the sales role. This is faster than the two-plus-two-weeks plan above. Use the longer plan as the default, since it gives a fairer chance and a clearer record. The shorter one fits a high-volume team with a short sales cycle, where a week holds enough calls to judge. Either way, publish the rule at hiring.

**Pay on cash collected.** Pay commission when the money arrives, not when the sale is booked. A buyer who pays in full pays the rep in full. A five-part payment plan pays the rep a fifth now and the rest as it comes in. This rewards firm closes and buyers who stay. He names it as the one pay change that reliably shifts behaviour. Changing commission terms must fit employment contracts and local wage law, so get it checked first.

**Cutting the bottom.** He removes the lowest performers on a schedule and says the rest rise. He has also reset a whole team by cutting deeply and asking those who stayed to commit to a higher bar. Present these as his practice. The cautions in "Low performers" in `parts/sales-team.md` apply in full: a fair chance, fair numbers, a product or lead check first, and employment advice before acting.

**Too many reps.** Compare how many calls a rep can take in a day with how many they get. Reps who are short of calls get pushy with the few they have. A smaller team with full calendars often sells more calmly and closes more.

**Contests.** He found cash collected up front the most useful thing to run a contest on. Pair it with refunds, as in "5. Leaderboards and contests" in `parts/sales-team.md`.

## Keeping belief up

A sale passes belief from the seller to the buyer, and trust carries it. A rep with nothing to pass cannot sell, however good the script.

**Belief drains.** Buyers pour doubt into reps all day. Someone has to refill it on a schedule. In a small business that is the owner.

**The one-question test.** Ask a rep: "How good is what we sell?" A quick answer with personal proof shows belief. A slow, hedged answer tells you something. Ask it privately. He asks in front of the team. That puts a person on the spot and gets a less honest answer.

**Started strong, then dropped.** They already had the skill, so more script training is the wrong fix. Something shook their belief, usually a complaint or a refund. Ask what they saw. If it was a real fault in the product, fix the product.

**The routines, strongest first:**

1. **A product that works.** Nothing replaces it.
2. **A customer on the team call.** A real customer tells their story live. Best of all, one a rep sold a few weeks ago.
3. **A weekly meeting of sales and customer success together.** Customer success means the people who look after buyers after the sale. They share wins in detail. They also tell sales which claims customers are misreading, so sales stops making them.
4. **Win readings.** Read one true customer result to the team each morning. Better when read by the rep who sold that customer.
5. **A steady flow of reviews.** Collect them as a routine, not in a rush.
6. **When sales dip,** have the head of customer care describe to the sales team everything that is done for a new customer.

**Timing.** He booked sales appointments on days when customers were visibly getting results, and says the team sold far better on those days. His example.

**Reminding beats teaching.** Experienced reps mostly need reminding why it works.

Belief must come from true results. If there are none to share, the job is the product, not the pep talk.

## The five numbers

Get last month's baseline before changing anything.

1. **Show rate.** Of booked appointments, how many turn up.
2. **Offer rate.** Of those who turn up, how many are actually given the offer. Some are not qualified. This is a gauge of lead quality.
3. **Closing rate.** Track it two ways: per person who showed, and per offer made. Per offer alone can be gamed by pitching only sure things. A rep whose offer rate is far below the team's is doing that.
4. **Share of cash collected up front.** Cash taken today divided by the total price sold. Read it next to closing rate. A high closing rate with little cash up front means small deposits from buyers who are not convinced.
5. **Units sold.** The result of the other four.

**Read the whole funnel.** Ask for each step's rate from first booking to payment and find the step losing the most people. A high closing rate can hide a funnel that turns most people away early. In one of his cases an in-house team closed at a lower rate than the outside team it replaced and still sold far more, because many more people reached the closing call.

**Per closer,** also track the show rate for that rep's own calls, their offer rate, and their losses grouped by named concern. Coach each rep on their own weak spot.

**Work on the biggest gap.** Compare each number with a sensible benchmark for your kind of sale and fix the one furthest off. Benchmarks vary widely by price, by in-person or phone, and by warm or cold leads. His figures (about 70 percent show rate for appointment businesses, about 40 percent closing rate for one mid-priced two-call sale) are from his cases. Use the user's own best month as the first benchmark.

**If show rate is low, check:**

- Are the ads aimed at cheap leads or at sales? Aim for cost per sale. Send the ad work to `hormozi-leads`.
- Is one person both calling new leads and reminding booked ones? Those are different kinds of work. Split them.
- How fast is the first contact? Leads that sit for hours go cold.
- Do callers try twice in a row? Call screening often blocks the first attempt.
- How far out are appointments booked? Same day or next day is best.
- Is there a reminder on the morning of the appointment? A personal voice note or short video from the closer helps.
- Is there an introduction between the booker, the closer, and the buyer right after booking, so trust carries over?
- **How many time slots are offered?** He calls this the biggest single driver. Offer appointments when buyers can come, such as evenings, not when it suits the seller.
- **What is the setter asked to check?** A setter is the person who books the call. On the first call they check two things only: the person has the problem and can reasonably pay. A setter who filters hard by quoting the price books less and helps nobody. Reward bookings that show.
- **Is the setter standard too low?** People work to the bar that is set.

The fuller method for each of these (calendar, speed, reminders, the work between calls) is in `parts/between-calls.md`. The numbers before a booking and a fuller setter checklist are in `parts/setting-and-qualifying.md`. The manager's daily blocks are in `parts/sales-drills-and-manager-day.md`.

**If closing rate is low, check:**

- **Shallow discovery.** One obvious question is not enough. Ask why the goal matters and what changes if they reach it. Different reasons need different pitches.
- **Obstacles left alone.** See "Obstacles vs objections" in `parts/objection-model.md`.
- **Symptoms:** arguing, hard closing, the rep talking more than the buyer.
- **Tone.** The same question can sound curious or hostile.
- **Asking once and giving up.** A rep should ask again after a concern is truly resolved. See "The three layers" in `parts/objection-model.md` for where that turns into badgering.

**If cash up front is low:** look at depth of discovery first. Convinced buyers choose to pay more at the start. Do not fix this number by pushing people to pay more than they can.

## One owner for sales and advertising

When marketing and sales are separate departments, each blames the other: bad leads against poor closing. They are one job. Both give a buyer enough information to decide. Advertising does it for many people at once. Selling fills in whatever advertising left unanswered, one person at a time.

- **Make one person answerable for customers coming in.** At first that is the founder. With one owner, the blame has nowhere to go. Ask: "Who is the one person answerable for new customers?"
- **Treat sales as the cash lifeline.** Build support around it. Do not resent it.
- **Keep complaints away from sellers.** An unhappy customer naturally calls the rep who sold them. That eats selling time and wears down the rep's belief, which shows in tone and closing rate. Give reps a named person or team to pass those customers to, and make sure the customer is truly looked after there. Handling cancellations belongs to `hormozi-money`.

Company-wide roles are in "The three core roles" in `hormozi-team`.

## Installing a new sales process

Owners assume the script is followed. Reps often remember about half of it. Five steps to change how a team sells:

1. **Secret shop.** Go through your own business as a customer, or send someone. Check: was there a form before the sale? Did they ask where I am now and where I want to be? Did they offer a package or a single visit? Was a next step booked?
2. **Gather the facts.** Recordings, the five numbers, what the shop found.
3. **Find the constraint.** Ask: "If I had just bought this business, what is the obvious first fix?"
4. **List the concerns the new offer will raise, and answer them before the price is shown.** Once price is on the table, the seller is heard less as an adviser.
5. **Roll out and drill.** Use "4. Daily drills" in `parts/sales-team.md`.

For teams with low skill or high turnover, build the key questions into the booking or checkout software as required fields, so a step cannot be skipped.

**Fix the words at the top.** Reps repeat the owner's slang to customers. Pick the plain, accurate term and use it yourself. His example is saying "prepay" in place of "pay in full".

Check local rules before recording or mystery-shopping calls.

## The fix order

In his case study he made the fixes in this order, and says the order mattered:

1. **The right sales leader first.** Without that person the other fixes do not hold.
2. **Ad targeting.** Aim at the right buyer and at sales, not at cheap leads.
3. **Team size and standards.** Fewer reps with full calendars, and a higher daily minimum.
4. **One person owning reminders** and the bridge between booking and the sales call, working from a checklist.
5. **The script.** Deeper discovery, and likely concerns brought forward.

His before-and-after figures are one client over two months. Teach the method. Do not promise the lift.

## What to hand back

1. A coaching-hour plan for each rep, and a blank log page.
2. A meeting calendar: who meets, about what, and how often.
3. Written standards and the improvement-plan rule, ready to give to new hires.
4. A belief routine: which of the six the team will run, and when.
5. The five numbers for last month, the biggest gap, and the checklist for that gap.
6. A fix order for the user's own team.
7. If they are changing the process: the secret-shop checklist and the five-step rollout.
8. The name of the one person answerable for new customers.
9. A list of what needs a legal check before acting.

## Mistakes to call out

- Managing by a weekly chat about open deals.
- Promoting the best closer to manager by default.
- Ten corrections in one session.
- No written record of what each rep was asked to change.
- Sending a rep who went cold to more script training.
- Keeping sales and customer care apart.
- Tracking closing rate only one way.
- Buying the cheapest leads.
- One person both booking and reminding.
- Too many reps for the number of calls.
- Few appointment times, set for the seller's comfort.
- Excusing rule-breaking from top sellers.
- Putting a rep on the spot about belief in front of the team.
- Saving all the feedback for the end of a role-play.
- Judging a team on closing rate while most people drop out before the closing call.
- Sales and marketing run as two departments that blame each other.
- Sellers fielding complaints all day.
- Assuming the script is followed without ever going through the business as a customer.
- Handing off sales and disappearing.
- Paying full commission on a sale that has collected only a deposit.

## Guardrails

- **Improvement plans and letting people go** are governed by employment law, which differs by place. Tell people the rules at hiring, apply them evenly, keep written records, and get advice before acting. Never single someone out for a reason the law protects.
- **Customer stories** shared with the team or in public need the customer's permission and must be true.
- **Cash up front is not the goal at any cost.** Do not reward reps for pushing buyers to pay more than they can carry. Count refunds against the number. Payment plans can be regulated.
- **Reminders and repeat calls** must follow local contact and consent rules.
- **Recording and reviewing calls** needs consent in many places. Tell buyers and reps. The same goes for secret shopping and for recording service calls.
- **Changing pay** (commission on cash collected, reduced calendars) must fit employment contracts and wage law. Give notice, put it in writing, and get advice before acting.
- **Honest selling is a standard too.** Review calls for true claims and respect for a no, not only for closes.
- **His numbers are his history.** Benchmarks, time splits, and results are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/sales-pay.md

# Sales Pay: what to pay on, base and variable, and setting commission

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales teams and sales pay (logged in SOURCES.md).

This part covers how he pays setters (people who book the sales call) and closers (people who run it): paying above market, paying everyone on closed sales, splitting pay between base and variable, working commission out backwards from target earnings, the inbound seat, and turning commission into a value per attempt. Total sales cost and stepped bands are in "What sales should cost" in `parts/sales-team-system.md`. Paying when the money arrives is in "Pay on cash collected" in `parts/sales-management.md`. Pay for roles outside sales belongs to `hormozi-team`.

## Ask first

1. What do setters and closers earn today, and what is each paid on?
2. What behaviour does that pay produce? Ask for one example.
3. What would a person with the skill this seat needs earn elsewhere in a year?
4. How many sales does a steady rep make in a week from the leads you supply?
5. What share of sales refund or cancel, and does commission come back when they do?
6. Who supplies the leads: the company, the rep, or both?

## Pay above market

His view is that paying sales roles more than the going rate can cost less overall. It brings better applicants, a shorter ramp, a higher closing rate, and lower turnover. It also wastes fewer leads on weak reps, and wasted leads are usually the bigger bill. A queue of good applicants has a second effect: no single rep can hold the team hostage.

Test it with the user's numbers: what does one lead cost, and how many leads does a weak rep use up in a month?

How this fits "What sales should cost": that section caps total sales cost at about a tenth of revenue when the company supplies leads, and says an easy warm sale does not need star pay. Both hold. Pay above market for the skill the seat truly needs, and check the total against the cap.

## Pay on closed sales

His later position: pay everyone on closed sales, setters included. He tried paying setters per booking, per show, and per qualified show. Each one produced its own distortion, such as bookings that never show or shows that could never buy. Paying on closes gave setters and closers one shared goal. Setters then screen properly and deal with concerns early.

**The exception he names:** long enterprise sales cycles, where a close may be months away. There, paying on qualified shows can fit, with "qualified" written down. See "The four checks before booking" in `parts/setting-and-qualifying.md`.

**When to use which.** Earlier teaching in this skill pays and measures setters on bookings that show ("Show-up steps" in `parts/between-calls.md`, and the "Three roles" table in `parts/sales-team-system.md`). Keep both ideas apart:

- **Measure** setters daily on shows. It is the number they can see and change this week.
- **Pay** on closes when the setter talks to the buyer long enough to screen them, and the sale closes within a pay period or two.
- **Pay on shows** when the setter only makes a brief first contact, when a qualifier sits between setter and closer, or when the cycle is long.

Ask: "What are setters paid on now, and what does that make them do?"

## Half base, half variable

Start from **target yearly earnings**: what a rep doing the expected job earns in a year. Split it about half base pay, half variable.

- The base eases desperation. A rep who must close today to pay rent pushes buyers.
- The variable ties the rep's income to results.

**Cannot afford a base yet?** Then the owner keeps selling. Commission-only pay is limited by wage law in many places, and calling a rep a contractor does not make them one.

He credits the even split loosely to research. Treat it as his rule of thumb, not a finding.

## Set commission backwards

Do not start from "what percent?" Start from what the seat should earn.

1. **Decide the skill the seat needs** for this product and process, and what that skill costs to hire per year. That is target yearly earnings.
2. **Halve it.** One half is the variable part.
3. **Divide the variable part by the sales you expect** a rep to make from the leads you supply. The answer is a flat amount per sale.

His worked example: a 100,000 target, 50,000 variable, so about 1,000 a week over 50 working weeks. At 12 expected sales a week that is roughly 83 per sale. His example. Setters use the same method with their own volume.

4. **Check the business can afford it.** Add up everything one sale costs in sales pay: the commission, that sale's share of the base, the setter's part, and payroll costs. In the example, base plus commission is already about 167 per sale. Compare the total with the gross profit on one sale (price minus the direct cost of delivering it). If it does not leave enough, change the offer, the price, or the target for the seat before hiring.

**If it must be a percentage,** base it on cash as it is collected, never on the contract value. A percent of contract value pays for deals that are signed and never paid.

**Reps who find their own business** are paid from what the business can afford to spend to win a customer, since no marketing money was spent. See "The outbound block" in `parts/pipeline-and-follow-up.md`.

**Rising tiers, later.** Once the team's numbers are stable, swap the flat rate for tiers that rise through the month and average the same at expected volume. Late-month sales then pay more, so nobody coasts after a good start. Watch for the side effects: buyers pushed at month end, or deals held back for the next month. If either shows up, flatten the tiers.

**When to use which.** "What sales should cost" sets stepped bands by closing rate. These tiers step by sales count. Use a flat rate while numbers are still moving. Use count tiers to stop coasting. Use closing-rate bands when reps get equal leads and the worry is wasted leads. Whichever is used, a refunded or cancelled sale comes back off the count.

## The inbound seat

Inbound leads are ones the company paid to get: people who answered an ad and booked. This extends "Separate inbound from outbound" in `parts/sales-team-system.md`.

- **Keep two teams.** Reps who are handed booked appointments stop prospecting, because being handed calls is easier.
- **Bought leads are the most expensive leads in the company.** Only the best closers get them. That makes the inbound seat the prize at the top of the ladder. It needs far fewer people.
- **Pay differs.** Commission per sale is lower, because the company paid for the lead. More sales and steadier income offset it.
- **If the two are already mixed:** tell the team plainly that combining the jobs was the owner's mistake, send everyone back to prospecting, and move the single best closer to inbound.
- **Testing a new paid lead source:** put a proven closer on it. That removes "the rep" as an unknown, so only the offer and the lead steps need tuning.
- **If a channel costs more per customer than the customer brings in,** pause it until that is fixed. The math belongs to `hormozi-money`.

"What sales should cost" says closers earn somewhat more than setters because the skill is rarer. That still holds across roles. The lower inbound rate is a difference between two closer seats, based on who paid for the lead.

## Price one unit of effort

Turn a vague activity target into money the rep can feel.

1. Take the rep's commission per sale.
2. Divide by the attempts it takes them to make one sale.

Example: 300 per sale and 60 calls per sale makes each call worth 5. The message becomes "each extra call is worth five to you", which is easier to act on than "make more calls". It works for doors, calls, or messages.

Use the rep's own real ratio, and recompute it as they improve. It is an average, not a promise for any one call.

## What to hand back

1. Target yearly earnings for each seat, and where the figure came from.
2. The base and variable split.
3. The flat amount per sale, with the working shown.
4. What each role is paid on, what it is measured on, and why.
5. The refund and cancellation rule.
6. If relevant: the inbound rate, the self-sourced rate, or month tiers.
7. Value per attempt for each rep.
8. A note that the plan needs a legal check and written terms before it is announced.

## Mistakes to call out

- Starting from a commission percentage copied from someone else.
- Commission on contract value.
- Commission-only pay that leaves reps desperate on calls.
- Paying setters per booking and getting junk bookings.
- Paying setters on closes when they never speak to the buyer long enough to screen.
- Paying below market and counting only the wage saved, not the leads wasted.
- Handing bought leads to prospecting reps and watching prospecting stop.
- The same commission for a lead the company bought and one the rep found.
- Volume tiers with no refund rule.
- Changing the plan often, or with no notice.

## Guardrails

- **Pay terms are legal terms.** Minimum wage, overtime, commission rules, clawbacks, and whether someone is an employee or a contractor all differ by place. Put the plan in writing and have it checked before announcing it.
- **Changing pay** needs notice and must fit existing contracts. A cut in commission rate, including for an inbound seat, is a pay change. Get advice first.
- **Clawbacks** on refunds must be written into the plan in advance and allowed locally.
- **Count only sales that stick.** Any plan that rewards volume needs a refund and cancellation check so it does not pay for overselling.
- **Regulated fields.** Health, legal, insurance, lending, and investment businesses may be barred from paying commission or referral fees, or may need licensed sellers. Check before setting any per-sale pay.
- **Never pay for pressure.** If a pay rule makes reps push buyers who said no, or hide terms, change the rule.
- **Be truthful about earnings** in job ads and interviews. State target earnings as what a rep doing the expected job earns, not the best rep's best month.
- **His numbers are his history.** Target earnings, the even split, the per-sale figure, and call values are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/sales-team-system.md

# Sales Team System: roles, ladder, hiring, and onboarding

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on building and scaling sales teams (logged in SOURCES.md).

This part covers how a sales team is put together: the three-role outbound system, the promotion ladder, who to hire, how to test them, the first two weeks, who should lead the team, using an outside sales team, and what sales should cost. The weekly habits (script, recordings, drills, contests) are in `parts/sales-team.md`. Coaching, meetings, standards, and reading the team's numbers are in `parts/sales-management.md`. Pay design and general hiring belong to `hormozi-team`. Writing the cold call or message itself belongs to `hormozi-leads`.

**Honest versions only.** His description of the hand-off between roles includes staged moments: a closer who pretends to be too busy, and a qualifier who says "I don't normally do this" when they always do. Those are left out. The honest hand-off is below.

## Ask first

1. What do you sell, at what price, and what is a customer worth over time?
2. Who sells today, and where do the conversations come from (ads, referrals, cold contact)?
3. Is the owner still the best or only closer?
4. How long is one full sales cycle, from first contact to a yes or no?
5. How many people have you hired to sell, and how did each do in their first cycle?
6. Can a new person see what they have to do to earn more or move up?

## Selecting vs training

His later view: great salespeople are mostly found, not built. Effort put into choosing well beats effort put into training someone weak.

- **The training math.** The same hours might lift a weak rep a little or lift a naturally strong one a lot. He would spend the hours on the strong one.
- **What natural looks like.** Easy rapport and energy from the first day.
- **What training is for.** With good people, training teaches your process and reminds them how good they are. It does not teach selling from nothing.
- **The first-cycle rule (his rule).** A rep who goes through one full sales cycle without a sale is unlikely to become a top performer. A cycle may be a day, two weeks, or a month. In his experience every strong rep sold in the first cycle and then improved.
- **Hire signal.** Hire when you feel you must have this person. "They could probably do it" is a no.
- **Where to look.**
  - If you can pay well: the best are already employed. Look in sales jobs with the same kind and length of sale as yours. Only the product changes, so they get going fast.
  - If you cannot pay well: interview far more people and use your own network. He adds that this is often a sign the price of what you sell is too low.
  - Happy customers often sell well because they already believe.
- **For the owner who dislikes selling:** learn it anyway. It is a core skill in a small business, and it is how you learn to recognise a good seller.

**How this differs from the rest of this repo.** `hormozi-scale` teaches a train-by-showing method: write the task down, do it in front of the person, then watch them do it. That treats skill as something you build. For sales roles he leans the other way: choose for natural ability, and use training to pass on the process. Hold both. Use train-by-showing for the process, the script, and the buyer's problem. Be honest that it will not turn everyone into a closer. `parts/sales-team.md` also records his earlier preference for hiring believers such as past customers over experienced closers. The common thread is belief plus early proof of ability.

**Group interviews and the smallest skill gap.** A later lesson, for roles with a short sales cycle:

- **Past sales experience on paper predicts little** for these roles, and screening by it slows hiring.
- **Group interviews.** Bring many applicants onto one call and give each a minute or two. Pick the ones who speak up, speak clearly, and encourage the nervous people.
- **Hire for the smallest skill gap.** Words like "kind" and "hardworking" are bundles of many small skills that take years to build. A script takes a few weeks. So hire people who already have the slow-to-teach traits, and teach the script.
- **It flips for rare senior expertise.** There, teaching your ways is quicker than teaching the craft, so hire the craft.
- **Pay.** Higher pay draws people with smaller gaps. Changing the pay plan later rarely changes behaviour, because the reward arrives too late. The exception he names is "Pay on cash collected" in `parts/sales-management.md`.
- **Fast, small feedback does change behaviour.** Post each win from the payment system the moment the sale is processed, not when the seller announces it.

How this sits with "Where to look" above: for a long or complex sale, experience in the same kind of sale still counts. For a short, scripted sale, traits beat the resume.

**Cautions for the coach.** The first-cycle rule is his experience, not a law. Before acting on it, check the rep had a fair shot: real leads, a script, recordings to learn from, and coaching. A product or lead problem looks the same as a weak rep. Ending someone's job is covered by employment law.

## Four interview tests

1. **Speed of reply.** How fast they answer your messages. You are a lead to them, so this is how they treat leads.
2. **Sounds sharp.** They will be the voice of the business.
3. **Listens.** Someone who talks over you will talk over buyers. Look for a person who can both listen and speak.
4. **Coachable.** Run a short role-play. Say you only want to hear how they think. Give one piece of feedback and have them try again. Taking the feedback without ego shows they can be coached. Doing better the second time shows they can improve. A bad reaction to feedback is a no.

Also match the kind of selling. Quick, high-volume sales and long, relationship-based sales suit different people.

Judge every candidate on the same tests. Keep the questions about the job, and check local hiring law.

## Three roles

His outbound system (outbound means the business makes the first contact) splits the sale across three jobs. He describes the shape as a tree: each level has about half as many people as the one below.

| Role | Job | Measured on |
|---|---|---|
| **Cold caller** | First contact. Books a meeting. Does what an ad would do. | Meetings booked that actually show up |
| **Qualifier** | A longer call that delivers real help, then offers the next step. | Shown meetings that move on to a sales call |
| **Closer** | Runs the sales call, the same as for an inbound lead. | Sales that stick |

**When it fits.** A phone team has to pay for itself. He says the thing sold needs to be worth a lot per customer for that to work, and gives a five-figure floor from his own business. Run the user's own numbers: cost of the three roles per sale against what a customer is worth. That math goes to `hormozi-money`.

**Start from a fixed input.** A set number of calls a day makes everything after it a formula. Ad results move from day to day.

**It builds slowly.** His outbound sales grew a little each month for over a year, in a straight line, because it grows by adding people. His rule: stay patient while each step is improving. Rethink it when nothing is.

**The cold caller**

- Short paid shifts. He used four hours a day because nobody calls well for eight, and it lets good people do it alongside something else.
- A set number of calls per shift. His was 100. His example.
- Training is short: the list, the phone, the script, recordings of past calls. He says about two days.
- Because training is cheap and the leads cost little, he does not over-screen callers. He lets many try and lets results sort them.
- The offer on the call is a free piece of real help the buyer would truly want, not a generic download. If it cannot be delivered at scale yet, deliver it by hand.
- Call pattern and lists belong to `hormozi-leads`.

**The qualifier**

- About three quarters of the call delivers the help that was promised. Truly deliver it. Use two or three reliable insights the buyer has not thought of.
- He often hires past customers here, because they know the work.
- **The switch.** Ask permission to step out of the helper role: "May I point something out?" Name the gap you saw. Say honestly that what you showed is a small part of what is possible. Ask if they know what the company does, and explain it briefly.
- **The live hand-off.** Bring the closer onto the call right then for a short hello, and set the next appointment together. He found people did not show up when the next call was simply booked. Meeting the closer's face fixed it.
- **Say what the next call is.** The closer states plainly that it covers the service, the price, and whether it fits. It is a sales call.
- Say "we just want to help" only if the free call really has no strings.

**The closer** runs `parts/sales-call.md`. He keeps upgrades with a separate team.

**Separate inbound from outbound** once volume allows. The buyers differ, and mixing them costs results.

**Smaller version.** A team too small for three roles can still use the ideas: one fixed daily input, real help before the pitch, a face-to-face hello before the sales call, and plain words about what the next call is.

## The promotion ladder

He calls it a farm system, after baseball's minor leagues. Each role is a level, and each level has rungs.

1. **Four rungs per role.** His names: junior, associate, standard, senior.
2. **Move up by hitting a published number.** Nothing else. Example: a caller moves up a rung after a set count of shown meetings.
3. **Space the rungs about two months apart.** His belief is that a salesperson's drive dips after six to eight weeks without visible progress.
4. **Each rung brings a new title and a small raise.** The raise is modest. Seeing progress is the point.
5. **The top rung earns the right to be considered** for the next role. It is not automatic. When growth needs another closer, pick the best fit from those who qualify.
6. **New closers get a short trial.** His was two weeks and ten sales calls. No sales means going back to the earlier role.
7. **People can move down.** Fall below the level's numbers and you return to the rung below. Publish this too.

Why he likes it:

- Low-paid entry jobs attract good people when the path to the top job is visible and can be walked on results alone. His path took under a year.
- It ends most "can I have a raise?" talks. The answer is on the wall.
- Turnover drops, because people can see what comes next.
- Closers who started with cold calls find warmer leads easy.

The small milestone raises for closers (a little more per deal at set counts of deals) work the same way.

The pay figures he quotes for each role are his history. Do not hand them to the user as targets.

His later teaching adds smaller steps, lead tiers as a reward, rungs set by deal count, and promoting closers only from setters. See "Career path: small steps and better leads" and "Setters first, closers from inside" in `parts/sales-hiring-and-training.md`, which say when each version applies.

## The profile of a sales leader

`parts/sales-management.md` says the best closer rarely makes the best manager. His later lessons say why, and who does.

- **The hard-driving closer** wants to win personally. Last week's rivals resist their coaching.
- **The attentive closer** also sells well, wants teammates to win, and enjoys one-on-ones. This type sometimes manages well.
- **The pure process person** with no feel for selling gets mediocre results too.

**The profile that worked for him** (on his third try): likes people, understands selling, enjoys watching reps improve, is organised, tracks numbers, and can repeat the same instruction endlessly without losing energy. The team's output is a diluted copy of this person.

- **If a promoted closer is failing as manager,** offer a return to the old role. Any change to someone's job needs the same care as in the guardrails below.
- **Finding one.** Senior people rarely answer job ads. Reach out directly or through a recruiter, to many people, with a short honest note saying the role looks like a fit and asking to describe it.
- **The owner must understand selling** in a company that lives on sales. Otherwise whoever runs sales holds all the cards on pay.

Interview questions for a sales leader are in "The manager's job" in `parts/sales-management.md`.

## Outside sales team or in-house

An outside closing team (a firm paid a share of what it sells) is a fair stopgap when nobody inside can sell and cash is needed now. Three costs to weigh:

1. **The fee.** A large share of collected revenue.
2. **Weaker results.** An outside team guards its own hourly earnings, so it tends to pitch only the sure things.
3. **A lower sale value for the company.** A buyer of the business marks down revenue that depends on an outsider.

**Order for bringing sales in-house:**

1. Hire the sales leader first.
2. Rebuild pay.
3. Rebuild the process one funnel number at a time. See "The five numbers" in `parts/sales-management.md`.
4. Hire and train reps in volume: recruiters screen, the leader gives final sign-off, and new reps study recordings and role-play before live calls. Decide on each new rep within about two weeks. See "The first two weeks".
5. End the outside contract only after the in-house team reliably beats it.

Training on live buyers is the most expensive training there is, so keep new reps off real leads until they pass the role-play test. His hiring speed and dollar results are his history. Read the contract terms and get advice before ending an outside agreement.

## What sales should cost

Ask first: what share of revenue goes to sales today, who supplies the leads, and how hard is this sale?

- **His target.** Total sales cost, management included, under about a tenth of revenue when the company supplies the leads. If reps find their own leads they are doing marketing too, and their share is higher. His target, not a rule.
- **Pay for how rare the skill is.** An easy sale to warm customers does not need star closers or star pay.
- **Pay setters and closers both on results.** A lift in show rate is worth the same as an equal percentage lift in closing rate. Closers earn somewhat more because the skill is rarer.
- **Stepped commission.** Set bands by closing rate. A minimum band keeps the job. The next earns recognition. Higher bands raise the commission rate. He expects the lowest band to turn over. Pair each band with a refund or cancellation check so higher rates are not won by overselling.
- **Add the non-cash column:** praise, coaching time, status markers.

Any band percentages should come from the user's own margins. The ones he mentions are illustrations. Pay design in general is in `hormozi-team`.

## The first two weeks

His onboarding for a new closer.

**Week 1: watch and practice. No real leads.**

- Listen to recordings of good sales calls for most of the day. His number was about 40. Check they were actually played.
- No good recordings yet? The owner sells and records some first.
- Study the script between calls.
- Role-play with the manager every morning.
- Pass a role-play test before taking a real lead: "Show me you can run this call."

**Week 2: half a calendar.**

- Half the day on real calls, so a learner does not use up too many leads.
- The other half reviewing their own recordings.
- Meet the manager at the start and end of each day.

**After:** hit the minimum standard (for example, a minimum closing rate) and they move to a full calendar. Tell them the standard on day one.

His later setter version and the gates for opening a calendar are "The setter bootcamp" and "Ramp gates" in `parts/sales-hiring-and-training.md`. How to set pay is in `parts/sales-pay.md`.

Teach the buyer more than the product in these two weeks. See "Train on the buyer's problem" in `parts/sales-team.md`.

## What to hand back

1. A view on whether a three-role system fits yet, from the user's own numbers. If not, the smaller version.
2. A one-line job and one measure for each role they will run.
3. An honest hand-off: what the qualifier says, what the closer says, and how the next call is described.
4. A ladder for one role: rungs, the published number for each, the raise, and the move-down rule.
5. An interview plan with the four tests.
6. A two-week onboarding calendar and the pass test.
7. If asked: a sales-leader profile to hire against, an in-house plan in order, or sales cost as a share of revenue with a band outline.
8. A list of what needs a legal check: pay terms, trials, demotions, ending a job, recording consent.

## Mistakes to call out

- Quitting outbound after a few slow months while each step is still improving.
- A generic freebie as the reason for the first meeting.
- Booking the sales call with no live introduction.
- Being vague about the next call being a sales call.
- Staged scarcity or pretend surprise in the hand-off.
- Hiring "good enough".
- Spending a year training a rep who showed nothing early.
- Calling a rep weak when the leads, the script, or the product are the problem.
- No visible path for jobs with high turnover.
- Giving a new rep a full calendar on day one.
- Over-screening callers when training is short and leads are cheap.
- The owner never letting anyone else take a sales call.
- Screening short-cycle sales hires by resume alone.
- Hiring for script knowledge and hoping to teach work ethic.
- Promoting the hardest-driving closer to manager.
- Ending an outside sales contract before the in-house team has beaten it.
- Star pay for an easy, warm sale.
- Changing the pay plan and expecting behaviour to change by itself.

## Guardrails

- **No staged moments.** Do not have staff pretend to be busy, pretend a favor is unusual, or script a "spontaneous" endorsement. Say what is true.
- **Cold contact is regulated.** Calling and texting rules, do-not-call lists, caller ID rules, and consent rules differ by place. Showing a local number that misleads people about who is calling may be illegal. Check before starting.
- **Pay by results** (per meeting, per sale) must still meet wage law. Whether someone is an employee or a contractor is a legal question. Put pay and ladder terms in writing.
- **Trials, demotions, and letting people go** are governed by employment law. Publish the rules, apply them the same way to everyone, and get advice before acting.
- **Hiring tests** must be about the job and applied the same way to every candidate. That includes group interviews: same time, same questions, and no judging on anything the law protects.
- **Commission-only pay, stepped bands, and outside closers** all sit under wage, contractor, and contract law that differs by place. Get local advice before setting them up or ending them.
- **Reward sales that stick.** Count refunds and cancellations against the number so the ladder does not reward overselling.
- **Recording calls** for training needs consent in many places. Tell buyers and staff.
- **His numbers are his history.** Call counts, booking rates, pay levels, and time to promotion are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/sales-team.md

# Sales Team: building, training, and managing people who sell

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales teams and sales training (logged in SOURCES.md).

This part is for an owner or manager with one or more people selling for them, or about to hire the first. The conversation itself is in `parts/sales-call.md`. Concerns and closing language are in `parts/objections-and-closes.md`. General hiring, pay, and management belong to `hormozi-team`.

Note for the coach: he has promised a full method for scaling a sales team in his talks but did not deliver it in the recordings studied. What follows is what he did teach. Do not fill the gap with invented steps and call them his. His later lessons do give more of the system. Roles, the promotion ladder, hiring, and onboarding are in `parts/sales-team-system.md`. Coaching, standards, and diagnosing the team's numbers are in `parts/sales-management.md`. Open slots, speed to a new lead, the rep's work between calls, show-up, and lead routing are in `parts/between-calls.md`.

## Ask first

1. How many people sell, and who closes best? Is the owner still the main seller?
2. Is there a written script? Ask to see it.
3. Are calls recorded and reviewed? How often?
4. What numbers do you track per rep (rep means salesperson)?
5. What does training look like in a normal week?
6. Do the reps believe in the product? Have they used it or met happy customers?

## The five habits

He groups steady sales results into five habits. He calls them five Cs:

1. **A conversation framework** everyone follows (CLOSER, in `parts/sales-call.md`).
2. **Call recordings.**
3. **A communication rhythm:** daily, weekly, monthly.
4. **Cutting the bottom** performers (see "Low performers" for the cautions).
5. **Competition.**

These are meant to fix results that swing from month to month, reps blaming the leads, and reps who are overloaded or idle.

## Build it for the average rep

Design the sales process so an ordinary, trained person can run it. A process only the owner or one star can run does not grow.

- Make the offer strong and the steps simple. A weak offer forces every rep to be a star. Offer work goes to `hormozi-offers`.
- Put the strongest, most likeable people in front of new buyers. First impressions go to the best.
- The more complex and costly the sale, the more the seller needs to know. A simple, low-priced consumer sale can run on a tight script. A large business sale needs someone who understands the buyer's world.
- He says he prefers hiring people who believe in the product, often past customers, and training them, over hiring experienced closers. That is his preference. Hiring method belongs to `hormozi-team`.

## 1. The script

- **Questions only.** Write the script as short questions under each step. No paragraphs. Reps who are handed paragraphs read them out and stop listening.
- The only non-question content is the three short stories or comparisons used at the pitch.
- **Two things are learned word for word:** the stories and the answers to common concerns. Everything else is milestones in order.
- A script copies the conversation a person who cares would have anyway. It is a guide, not a cage.
- Check the script against the honest rules: the price is said clearly, no claim is stretched, and nothing is slipped in.

Hand back: a one-page script with CLOSER steps as headings and three to five questions under each.

**One shared script first.** His later lessons make this step one of any turnaround: every rep follows the same script exactly. Without that, training cannot be measured and a change cannot be tested. With it, one edit changes everyone. The standard becomes "a rep who followed the script and lost did well." If everyone follows it and few close, the script gets changed, not the people.

**"We have no sales process"** is usually untrue. Record about 50 of your own sales conversations (with consent), lay them side by side, write down the steps that repeat, and train on that.

**Script creep.** Reps keep whatever they happened to say before a sale that closed: an extra question, a longer story. Over months the call grows with no gain, and longer calls mean fewer calls a day. Every month or so, compare the live call with the written script and cut back to the shortest wording that works. The owner taking five calls is a quick way to see what can go. A script is short: about a dozen questions, each with a follow-up or two. Reps should know it cold, because nobody listens well while hunting for the next line.

**A bonus for following the script.** On top of commission, pay a small fixed amount for each call where the rep followed the script, closed or not. A rep who goes off-script and happens to close learns the wrong lesson. The size matters less than the signal that they did it right. Steps:

1. Define "followed" as a short checklist that can be scored from a recording.
2. Score a sample of each rep's calls weekly.
3. Pay promptly.
4. Review the script monthly using the scored calls.

His amount was a few dollars a call in a high-volume chain. His example. The script must pass the honest rules above, or the bonus pays for pressure.

**Clicks and checkboxes.** Use this when several sites or sellers close at different rates on the same in-person offer. It removes the person-to-person variation. Two formats:

- A laptop turned toward the customer, with slides. The seller reads through and asks for the sale at the set point.
- A clipboard with the script as a checklist. The seller ticks each step, circles the recommendation, and turns it round. The sheet is filed with the contract so a manager can see the steps were followed.

Build either from what the best closer does every time. Test in one site, then roll out. One warning sign: a site where most customers pay nothing out of pocket never has to sell, so the skill fades and staff start calling paying prospects "bad leads". The cure there is training, not new leads.

## 2. Record and review calls

- Record every sales call where the law allows and the buyer has been told. Reps keep closer to the script when calls are recorded, and recordings settle "the leads are bad" arguments with facts.
- **Consent first.** Many places require that everyone on a call agrees to recording. Tell buyers at the start. Tell reps in writing that calls are recorded and why. Check local law.
- Store recordings safely. They hold customers' private details.
- **Game tape.** Have each rep re-watch their own best calls to see what they did on good days. New reps watch a strong rep's best calls. Studying only bad calls teaches less.
- What to look for is in "Review your own calls" in `parts/sales-call.md`.

## 3. Huddles and one-on-ones

**Daily huddle.** Short. Share real customer wins so reps remember why they sell after a day of hearing no. He noticed his team sold best right after hearing customer success stories. Put fresh, true wins in front of the team before call blocks.

**Weekly one-on-one.** Each rep brings three recorded calls: their best, their worst, and a typical one. Ask the rep to show the exact moments where they:

1. Got the buyer to name the problem.
2. Went through what the buyer had tried before.
3. Asked for the sale.
4. Handled a concern.

A missing moment is the thing to fix that week. The two most common: never asking for the sale, and skipping the problem questions.

**Monthly check.** He mentions it only in passing. Use it to look at each rep's numbers over the month and at team trends.

**Core rule:** every rep asks for the sale on every call.

## 4. Daily drills

His team's routine was about an hour a day, five days a week. Treat the length as his example and fit it to the team.

1. Read the script out loud.
2. Drill the common concerns in pairs: "I need to think about it", "I need to ask my partner", "it's too expensive". One plays the buyer, then swap.
3. Review a call recording together: what went right, what went wrong, what to say next time. Then practice that line.

Train two skills: speaking (words, order, and tone without thinking) and listening (hearing the buyer well enough to restate it).

Untrained reps should not be making up answers to concerns on live calls. Drill first.

**One fix at a time.** Details from his later lessons:

- Practise one part a day: the opening, the close, or one concern.
- Give one correction, then have the rep do it right three times in a row before moving on. Nine corrections at once discourage and fix nothing.
- When reading the script aloud, a slip in wording or tone means restarting that part.
- In a one-on-one the rep should be the one talking: ten to thirty repeats of one or two lines. If the manager talks for the hour, it is wasted.
- In group tape review, the rep on the recording critiques themselves first. The team then names only what went well.
- The test of learning is same situation, different behaviour.

How to run a live role-play is in "Stop, show, redo" in `parts/sales-management.md`. His later fixed weekday rotation, a memorising drill, and feedback wording are in `parts/sales-drills-and-manager-day.md`.

## Closing rate = skill x conviction

Two simple equations to coach with:

- **Closing rate = sales skill x conviction.** Conviction means how strongly the rep believes the product will help this buyer. A rep with modest skill and strong belief still sells. A skilled rep who doubts the product struggles.
- **Total sales = closing rate x activity.** Activity is calls, follow-ups, and speed of follow-up.

Conviction counts twice. It lifts the closing rate, and it drives activity, because a rep who thinks the product helps follows up sooner and more often.

**Belief is a scale.** Do not ask "do you believe in it?" Ask "how much, from 1 to 10, and what would make it higher?"

**For the manager:**

1. Spend more coaching time on belief and less on wording tweaks. Skill is still the base.
2. Let reps use the product, or sit with customers who have.
3. Share true customer results daily.
4. Fix what is broken in the product. Do not blame customers for poor results. Ask what would have helped that customer succeed and close that gap.
5. If there are no real success stories, fix that before training anyone harder.

**Why reps fade.** Reps burn out less from hearing no than from feeling bad about what they sell. A rep who learns the product is not what they were told is stuck between needing the income and wanting to be honest. If a strong starter fades, ask what they have seen. Listen to the answer. It may be telling you about the product.

Belief must rest on the product truly fitting the buyer. Do not coach reps to act sure about something that does not work.

**Consistency is a skill.** A rep who is strong one week and flat the next has not proved that sales is wrong for them. Keeping effort steady is a skill with a gap in it, and it can be trained. A "hot streak" is a set of specific behaviours (the pauses, the tone, asking for the sale) that can be done on purpose on every call. Find them in that rep's best recordings and drill them. Have each rep track their own funnel, not only closing rate: share booked, share who show, share given the offer, share closed, and cash collected. A lift at any step is worth as much as the same lift in closing.

## Train on the buyer's problem

Most sales training is product facts. He would spend most of it on the buyer.

- A rep who describes the buyer's problem wrongly loses the sale, however well they know the product.
- A rep can only be sure the product fits if they know the problem it must fit. This matters most when the rep is not the same kind of person as the customer.
- Teach reps: who the buyer is, what their day looks like, what they have usually tried, what it costs them, and the words they use.
- Have reps listen to real customer calls and read real customer stories.
- Reps should not open by talking about how big or impressive the company is. The buyer cares about their own situation.
- Test: a few minutes into a call, can the rep state the buyer's key numbers and biggest struggle?

## 5. Leaderboards and contests

- **Leaderboard:** visible to everyone, updated daily.
- **Announce each sale as it happens:** a bell in the office, or a post in the team chat when remote. It builds a feeling of momentum.
- **Contests:** about six weeks long, in small teams (he uses threes), not every person for themselves. Teams share what works and cheer each other on. Winner-take-all contests turn a team cutthroat.
- **Prize budget:** his rule of thumb was about a quarter of one month's pay per person. His example, not a rule.
- **Team stretch goal:** his later detail is a shared target about 10 to 15 percent above normal, with strong and weak reps mixed in each small team so rivalry stays friendly. Six weeks is long enough to believe in and short enough to feel near.
- **Visible progress in a repetitive job:** small pay steps at set deal counts, and low-cost status markers earned at set totals. Praise in public, extra coaching time, and small perks count as pay too.
- **Keep it clean.** Count only sales that stick. Take cancelled or refunded sales back off the board. A contest that rewards sales at any cost will get overselling. See "Numbers for each rep".

## Numbers for each rep

Track each rep with paired numbers: one for volume and one for quality, side by side. A volume number alone rewards pushing people in. A quality number alone rewards doing very little, very carefully.

| Volume | Paired with quality |
|---|---|
| Conversations held | Share of booked calls that showed up and were handled |
| Sales made | Closing rate |
| Money collected | Refunds, cancellations, and chargebacks from that rep's sales |
| Follow-ups sent | How fast new leads get a first reply |
| New customers | Share still a customer at 30 or 90 days |

- A rep with the most sales and the most refunds is overselling. Listen to their calls for stretched promises. See "Set honest expectations" in `parts/sales-call.md`.
- Before blaming a rep for a low closing rate, check the pipeline: right promotion, prospect, price, product, and process. If those hold and the script works for others, it is that rep's delivery or belief.
- Small gaps separate great from average, like a slightly better batting average. Look for steady reps who can repeat good days.
- The pairing of sales with refunds and retention is this skill's safeguard, built from his point about overselling. He stresses activity and closing rate. Present the pairing as good practice, not as a quote.

## How many calls the team needs

Work backward from the goal to a calendar.

1. Start from the number of new customers needed each month.
2. Divide by the closing rate to get conversations needed.
3. Divide by the show rate (the share of booked people who turn up) to get bookings needed.
4. Divide by selling days to get calls per day. Then divide by what one rep can handle to get reps needed.
5. Block the time. For each activity: how long one takes, how many per week, who does it, and when.

Points to teach:

- **Sell on enough days.** Selling two days a week makes the volume close to impossible. Spread it over five or six.
- **Decide what "good enough" numbers are** and plan from them. Rates improve in small steps. Waiting for perfect numbers means never growing.
- **Rejection is built into the plan.** If the team needs 200 conversations at one in two, 100 people will say no. Teach reps to recover quickly and move on.
- His example of a full-time seller was about ten half-hour meetings a day. His example. Check what is sustainable for the user's team.
- If the owner cannot yet afford the rep the math calls for, the owner sells until the revenue covers the hire.

The full version of this math, starting from customer count and churn, belongs to `hormozi-scale`.

## Low performers

His practice: regularly let go of roughly the bottom tenth of the sales team, even when the team is doing fine. He says team results rose each time. That is his claim from his companies.

Present it as his practice, not a must. Before anyone acts on it:

1. Check the rep was given a fair chance: a script, drills, call reviews, and enough leads.
2. Check the numbers are fair. Compare like with like (same lead source, same period), and look at paired numbers, not sales alone.
3. Tell the rep clearly where they stand and what must change, with a time frame.
4. Check for a belief problem or a product problem before deciding it is the person.
5. Ending someone's job is governed by employment law, which differs widely by place. Get proper advice first.

## What to hand back

1. A one-page question-only script.
2. A weekly rhythm: daily huddle, weekly one-on-ones (three calls each), monthly check.
3. A daily drill plan with the three concerns to practice.
4. A paired scorecard for each rep.
5. A belief plan: how reps will see true customer results and learn the buyer's problem.
6. A contest outline, if wanted: length, teams, prize, and the "sales that stick" rule.
7. Calls per day and reps needed, from the backward math.
8. A list of what needs a legal check: recording consent, commission and contest terms, any ending of a job.

## Mistakes to call out

- Scripts written as paragraphs.
- Not recording calls, or recording without telling people.
- Reps who never ask for the sale or skip the problem questions.
- Letting undrilled reps improvise on concerns.
- Training only on product facts and wording.
- Ignoring whether the team believes in the product.
- Blaming leads or reps before checking the pipeline.
- Tracking sales alone, with no quality number beside it.
- Winner-take-all contests.
- Paying or praising for sales that later refund.
- Selling only one or two days a week.
- Blaming customers for poor results.
- Building a process only the owner can run.
- Every rep saying something different, so nothing can be tested.
- A script that grows every month and is never pruned.
- Praising an off-script close.
- Six corrections in one review.
- Reading a rep's uneven weeks as proof they cannot sell.

## Guardrails

- **Recording consent.** Tell buyers and reps that calls are recorded. Rules differ by place and some require everyone's agreement. Check local law, and protect the recordings.
- **Honest selling is a team rule.** Reps must state prices clearly, make only true claims, and respect a no. Review calls for this, not only for closing. Do not reward a rep for sales won by overpromising.
- **No pressure culture.** Leaderboards and contests should push effort and skill, not pushing buyers who said no.
- **Pay, commission, contests, and prizes** can have tax and employment rules. Put terms in writing and have them checked. That includes a per-call bonus for following the script and pay steps at deal counts.
- **Letting people go** is governed by employment law. Get advice before acting. Never single someone out for a reason the law protects.
- **His numbers are his history.** Team lift, prize sizes, calls per day, and drill length are examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/setting-and-qualifying.md

# Setting and Qualifying: the numbers before the booking, who gets through, and who to call first

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on sales teams and appointment setting (logged in SOURCES.md).

This part covers the work before the sales call: the four numbers a setter (the person who books the call) is read on, what a setter checks before booking, which leads to call first, and what to do when plenty of calls happen and almost nothing closes. The numbers from the booking onward are in "The five numbers" in `parts/sales-management.md`. Show-up is in `parts/between-calls.md`. The words of a cold call belong to `hormozi-leads`.

## Ask first

1. For last week: dials made, calls that reached a person, real conversations, bookings.
2. At what hours do your buyers pick up?
3. What does a setter have to confirm before booking someone?
4. Of the calls that did not close last month, what was most often missing: money, the decision-maker, a real need, or urgency?
5. In what order are leads called today?
6. Who signs for the purchase, and who has to change what they do each day?

If one person sets and closes, the same numbers and checks apply. They just do the checks in the first minutes of the call. If there are no leads to call yet, start with `hormozi-leads`.

## Setter numbers: cause and fix

Four numbers sit before a booking. Find the weakest and use its fix.

| Number | Usual cause when low | Fix |
|---|---|---|
| **Dials** | Not enough fixed dialling time | Set dialling blocks. No long break after a booking: the best moment to get the next one is right after the last. |
| **Connect rate** (dials that reach a person) | Usually systems, not skill | Find the hours buyers answer and concentrate dialling there. Check nobody is skipping dials. Then check for numbers flagged as spam and a list that has been called too often. The cure for both is fewer, better calls and a registered number, not swapping numbers to get past the flag. |
| **Connect to conversation** | A weak opening | Review only the first 30 seconds of many calls. Role-play the opening ask, such as "Can I take 30 seconds to see if this is relevant?", and the early brush-offs. |
| **Conversation to booking** | Thin discovery, or the pre-call material was not seen | Deeper questions. Book same day or next day by default, and never more than about four days out. Book a time when they can give full attention. |

**Follow-up pattern for a new lead (his data).** A text at once, then about seven attempts, each a double dial, front-loaded over four days. A second set of seven added little in his team. Use the shape: fast, front-loaded, then stop. Do not copy the count. Seven double dials is fourteen calls in four days, which feels like harassment to many people and breaks call limits in some places. Start with one or two attempts a day at different hours.

This sits upstream of "If show rate is low, check" in `parts/sales-management.md`. His counts are from his own outbound team.

## The four checks before booking

Two levers run any sales process: education (the buyer has the right information) and qualification (the right person is on the call). When almost nobody closes, the wrong people are reaching the closer.

The setter checks four things:

1. **Budget.** They can invest. If they have the money but it is tight, ask whether this is their most important problem right now. If they do not have it, stop there, and point them to something cheaper or free. People who cannot pay are not booked, and nobody is asked to borrow.
2. **Authority.** They decide alone, or every decider will be on the next call. If that cannot happen, the person present sees the material, and the next call is framed honestly as a fit call.
3. **Need.** A result they want, in their own words, plus a real obstacle. A want with no obstacle is not enough. An obstacle they are already fixing is not enough.
4. **Timing.** They want it solved soon.

**Before confirming.** If there is any hesitation, ask what would be a deal breaker. Sort the answer into logistics (time, place, who attends) or value (not yet convinced it is worth it), and deal with that one.

Ask: "Which of the four did your no-sale calls most often lack?" Tighten that check first.

**When to use which.** "If show rate is low, check" in `parts/sales-management.md` says a setter checks two things only (has the problem, can reasonably pay) and should not filter hard by quoting the price. That fits a low-priced or simple sale, and a team short of bookings. Use all four checks when closers' time is the scarce thing, the price is high, or closers keep meeting people who cannot buy. None of the four needs the setter to pitch the price. A budget question can use a true range, as the form in "Free sales call, qualified on ability to pay" in `parts/call-setup-and-opening.md` does. If the lead asks what it costs, give the true range.

## Call the best leads first

Do not call leads in random order.

1. **Pick the two facts that best predict a sale.** For a business service these might be monthly spend and yearly budget. Set a line for each.
2. **Add those two questions to the opt-in form.**
3. **Call in order:** people who pass both lines first, those who pass one next, the rest only with spare time.

This works even when the dialling tool cannot score leads.

- **Give a reason to leave a phone number,** such as a free personal assessment that is truly delivered.
- **Staff to the flow.** Add up every daily source of leads and work out how many callers that needs. See "How many calls the team needs" in `parts/sales-team.md`.
- **Parallel diallers.** For low pickup rates, a tool can ring several numbers at once and connect whoever answers to a free rep. It works better with a bigger team. It is also heavily regulated. See the guardrails.

How this fits "Best leads to best closers" in `parts/between-calls.md`: that section decides which rep gets a lead. This decides which lead gets called first. Use the same scoring facts for both.

## Aim the pitch at the person who can block it

When plenty of demos or calls happen and almost none close, adding salespeople multiplies the waste. Check who the pitch is aimed at first.

In many sales to organisations, the person who gains is not the person who has to do the work. The owner gets the saving. The manager gets extra tasks and no extra pay, and can quietly stall it.

Ask three questions:

1. Who signs?
2. Who has to change what they do each day?
3. What does that second person gain or lose?

If they are different people, rebuild the pitch around the one who can block: what gets easier for them, what they are protected from, and how it makes them look to their boss.

Example: energy-saving software for buildings stalls with landlords for years. It moves once the pitch speaks to the site manager's workload, not only the landlord's bill.

Getting every decider onto the call is "3. Decision-maker" in `parts/objections-and-closes.md`. Where this sits among the other fixes is "The fix order" in `parts/sales-management.md`: check it before adding reps.

## What to hand back

1. The four setter numbers for last week, the weakest one, and its fix.
2. A dialling schedule built around the hours buyers answer.
3. The opening line to drill, in the user's own words.
4. The four checks as questions a setter can ask, and what happens when one fails.
5. The two scoring facts, the form questions, and the calling order.
6. For a sale to organisations: who signs, who does the work, and a pitch outline for the second person.
7. A list of what needs a legal check before dialling.

## Mistakes to call out

- Coaching the script when the real gap is dialling time.
- Long breaks after every booking.
- Blaming setters for a low connect rate caused by flagged numbers or a worn-out list.
- Reviewing whole calls when the loss is in the first 30 seconds.
- Booking a week out.
- Booking people who cannot pay or cannot decide, then blaming the closer.
- Calling a "bring your partner" call anything other than what it is.
- Calling leads in the order they arrived.
- Asking for a phone number with nothing offered in return.
- Hiring more salespeople to push a pitch aimed at the wrong person.

## Guardrails

- **Cold contact is regulated.** Consent, do-not-call lists, calling hours, how often one person may be contacted, texting, and caller ID rules differ by place. Showing a local number that misleads people about who is calling may be illegal. Check before starting.
- **Automated and multi-line dialling** has its own rules in many places, including consent and limits on calls that connect to nobody. Get local advice before using a parallel dialler.
- **Say what the next call is.** A sales call is described as a sales call. A fit call is a real fit call.
- **Qualifying is not prying.** Ask about budget and deciders respectfully, and never on a trait the law protects.
- **Never book someone who cannot benefit** just to hit a number, and never push someone who cannot afford it to find the money.
- **Free assessments** must be truly free and truly delivered.
- **A clear no ends the attempts.** Honour opt-outs at once.
- **His numbers are his history.** Attempt counts, booking windows, and rates are examples from his team.
- This is not legal, tax, or financial advice.

---

# FILE: parts/trust-and-payment.md

# Trust, Recommendations, and Taking Payment

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on recommending products, persuasion, and collecting payment (logged in SOURCES.md).

This part covers four things that sit around the close: earning trust by telling a buyer what not to buy, recommending a set of items so they get used, handling a budget, and taking payment without it falling apart. It ends with six well-known persuasion principles and the honest way to use each. The main call is in `parts/sales-call.md`. Concerns are in `parts/objections-and-closes.md` and `parts/objection-model.md`.

**Honest versions only.** Some of his versions of these moves rely on a small pretence: calling something "policy" when it is not, asking for ID only to get a wallet into view, or handing the buyer a flattering label to hold them to. Those are left out or replaced with a version that is true.

## Ask first

1. What do you recommend to buyers besides the main thing? List every item, with its price and what it is for.
2. Which of those items do you honestly think some buyers do not need, or could get cheaper somewhere else?
3. How do you take payment today, and what ways of paying can you accept?
4. How often does someone say yes and then not pay? What do they say?
5. What proof do you have (reviews, results, credentials), and where does a buyer see it?

## The help or manipulation test

Use this before any persuasion move.

**The test:** if this buyer knew everything you know about the product, would they still buy? If yes, helping them decide is help. If no, you are misleading them, and no wording fixes that.

His view is that all persuasion changes behaviour, and what makes it help is believing the product is good for this person and acting in their interest. Buyers usually want to believe the seller. The seller's job is to give their careful side true reasons.

## Steer them away from what they don't need

He calls the items you talk a buyer out of ghost products. When a seller advises against something they could have sold, the buyer sees someone acting on their side, and trusts the rest of the advice more.

**The honest rule:** the advice must be true. Recommend against an item only when the buyer really does not need it, or really can get it for less elsewhere.

Steps:

1. Lay out the full list of what you could recommend.
2. For this buyer, find the true cases. Three kinds:
   - **Buy it elsewhere.** It costs less somewhere else. Name where and roughly what it costs.
   - **You don't need it.** It does not fit this buyer's goal. Cross it off in front of them.
   - **Not yet.** It is useful later, not now.
3. Say it plainly and early, before recommending the rest.
4. Then recommend what they do need, with the reason for each.

Points to teach:

- **For services.** Name a piece of the work that is not your strength and would cost them more through you, and offer to introduce someone good. Example: "The bookkeeping clean-up isn't what we're best at and you'd overpay with us. I'll send you the name of someone who does only that."
- **On the same side.** The aim of any sale is to end up shoulder to shoulder with the buyer, looking at the decision together.
- **Do not dodge a poor fit or an out-of-stock item.** Steering them away openly earns more than avoiding the subject.
- He picks low-profit items to steer people away from, and ended up not stocking some of them. Fine, as long as the advice is still true for the buyer. If the item the buyer does not need is your most profitable one, the honest advice is still "you don't need it".
- **A staged giveaway is a trick.** Listing something only so you can look generous by removing it is the dishonest version. Do not coach it.
- His take-up numbers for this are very high. They come from in-person add-on sales right after a service sale. His history, not a forecast.

## Show it working

A demonstration raises the buyer's belief that it will work for them more than any claim. Ask the user: what could you do in front of the buyer, on their own problem, in a few minutes?

- An agency plays a short recording of a real lead it produced, then asks whether the buyer could handle that many a month.
- A software seller does the prospect's own task live on the call.
- A bookkeeper cleans up one month of the prospect's messy accounts on a shared screen before talking fees.

The demo must be typical of what the buyer will get, not a staged best case. Recordings of real customers or leads need their permission.

## Prescribe, don't list

For recommending a set of items after the main sale. (For selling the main service itself as a personal plan, open `parts/diagnostic-sale.md`.) He calls it a prescriptive close. It works because the buyer can picture using each thing. It also makes the seller a better coach, since items that get used produce results.

1. For each item, say the benefit in one line.
2. Say exactly how to use it: how much, how often, when.
3. Ask what they already do every day without fail: a morning coffee, brushing teeth, a commute.
4. Attach the item to that habit and that place. Example: "Keep it next to the kettle and take it while the kettle boils." This avoids building a new habit from nothing.
5. Repeat for each item.
6. State the total price clearly.
7. Ask one simple question. If a card is on file, ask whether they would like to use it for this. That needs a clear yes for this charge and this amount.

What the add-on is and how it is priced belongs to `hormozi-money`. The short checkout version is "Add-ons, said honestly" in `parts/objections-and-closes.md`.

## When they say they are on a budget

When the buyer asks the price of the set, or pushes back on it.

1. Ask: "Are you working to a budget?" Take the answer at face value.
2. Offer to rank the items from must-have to nice-to-have.
3. Remove the lowest one and give the new total.
4. If it is still too much, remove the next.
5. Each time, say what they will need to do to cover the gap that item filled. Example: "Without the meal plan you'll be working out the portions yourself. Here's how to do that."

Rules:

- **Never suggest the removed item did not matter.** If it did not, it should not have been on the list. If it did, say what replaces it.
- The buyer may choose to put an item back once they hear the trade-off. That is their call. Do not exaggerate the trade-off to get there.
- He also asks what the buyer will spend less on now that they are starting something new. Only go there if the buyer raises it. Do not go through someone's spending for them.
- If the true must-haves are still out of reach, say so and help them start with what they can do.

## Taking payment at the close

Many sales fall apart between "yes" and the payment going through. "I left my wallet at home" is rarely about the wallet. It usually means something earlier in the sale was not finished.

**First, tell the two problems apart.** Short on money today, or unsure about buying? The fix is different.

1. **Confirm before money moves.** Say what they are buying, the price, and when they will be charged.
2. **Ask plainly how they would like to pay.** Example: "Which card would you like to put this on?" If you truly need ID for the agreement, ask for it and say why.
3. **Have more than one way to take payment.** Card, phone wallet, and bank debit if your payment processor supports it. One method only is a common and avoidable leak.
4. **If the card they want is not with them,** offer the choices openly:
   - Pay another way now (phone wallet, bank debit).
   - Put a different card on file today and swap it later. If you delay the charge so they can swap, say the exact day it will be charged. Agree a time to speak and keep it.
   - Come back to it at an agreed time.
5. **If the money is not there until payday,** ask which day that is and date the first payment for then. Put it in writing.
6. **Check intent directly.** "Do you still want to do this?" A clear yes means carry on with a fallback. Hesitation means payment is not the block.
7. **If the hesitation is about the purchase,** step back from the paperwork. Tell them not to worry about signing for a moment, and return to why they came, what they want, and what they have tried. Then ask again, or let them go.

**Trial to paid, said plainly.** When a free trial leads to a paid plan, say it in one clear sentence at the moment they agree: how long it is free, what it costs after, the date of the first charge, and how to cancel. Example: "The first two weeks are free. From the 15th it's forty a month on this card until you cancel, which you can do by text." Get their yes to that sentence. Nobody should be surprised by the first charge.

**In person, at the door or the desk.** Keep it simple and free of errors. Use a card reader or a secure payment link. Read the plan and price back to them, and get a signature on the written terms. A small habit that helps when asking any stranger for something: use their name, be warm, and make the request small and specific.

**What is changed from his version, and why:**

- He asks for ID first because it gets the wallet into view, which makes "I have nothing on me" hard to say. Asking for a document you do not need, to corner someone, is a pretence. Ask for ID only when it is truly required.
- He frames taking a fallback card as standard policy. Say "it's our policy" only if it is a written policy.
- He has the buyer read bank details off their phone. Bank debit is fine when the buyer chooses it and enters or confirms the details through your payment system. Do not copy account numbers onto paper or into notes.
- In one in-person story he copies the card details down by hand. That is risky and may breach card-handling rules. Use a reader or a secure link.
- His figure for how often the routine settles the matter is his rough estimate. Do not quote it.

**Mistakes here:** treating the missing card as the real problem, having one way to pay, letting someone leave with no next time agreed, and charging a card on a different day than the one you said.

## Six persuasion principles, used honestly

These come from Robert Cialdini's book "Influence". He applied each in his gyms and sales rooms. For each one: the idea, an honest use, and the line not to cross.

| Principle | The idea | Honest use | Do not |
|---|---|---|---|
| **Giving first** (reciprocity) | People want to give back to those who gave to them. | A small real kindness before the decision: a drink at the door, a useful free answer. Find your own cheap, sincere gesture. | Give with strings attached, or remind them what they "owe". |
| **Consistency** | People act in line with what they have said. | Get small real agreements during the call and refer back to the buyer's own stated goal at the ask. | Plant a flattering label ("you're clearly a decisive person") and use it later to corner them. |
| **Social proof** | People look at what others like them did. | Show real reviews and results where buyers can see them. His example: a lobby wall covered with framed reviews and client photos. | Fake, cherry-picked, or paid-and-undisclosed reviews. Photos used without permission. |
| **Liking** | People say yes to those they like. | Sincere interest. See "Acknowledge, compliment, ask" below. | Empty flattery. |
| **Authority** | People trust a proven source. | Show true credentials and, above all, a track record. | Call an in-house certificate anything other than in-house. |
| **Scarcity and urgency** | Limits make people act. Urgency is about time. Scarcity is about how many. | State the real limit: the true number of places or the true end date. Honest limits still work. | Invent a limit or a deadline. See `hormozi-offers`. |

**Acknowledge, compliment, ask.** A three-beat reply for building rapport fast. Say back what they told you. Tie it to a good trait, sincerely. Then ask the next question. Example: "So you've run the shop alone for six years. That takes real stamina. What made you look for help now?" If the compliment is not true, skip it and just acknowledge and ask.

**Your own mood is part of it.** Buyers respond to how the conversation feels. A seller doing many consults a day needs a way to reset between them. He kept something playful by his desk. Have the user pick their own.

**The proof question.** When a buyer doubts, ask how much proof they would want to see, then show what you really have. It is also covered under "What the buyer must believe" in `parts/objection-model.md`.

## Frame the price as a return

Left alone, a buyer treats a price as a cost. The seller's side of any price talk should show it as money put in for something back. Not "it costs five thousand", but "for five thousand you save about fifteen thousand in upkeep over three years".

Then back it with figures the buyer can check. Example: a window fitter gathers recent sale prices of nearby homes with and without new glazing. If the homes with it sold for about as much more as it costs, it nearly pays for itself and they enjoy it meanwhile. If the gain is half the cost, say half. Recent figures from the buyer's own area are strongest.

Ask the user: "What does the buyer get back, in money or time, and where can they see proof of that?"

Use only real, recent, relevant figures. A past pattern is not a promised return, so say that. Where no honest return can be shown, do not use this frame. How to say the number itself is in "Saying the price" in `parts/discovery-pitch-and-voice.md`.

## Getting practice fast

His advice for a new seller: work somewhere with a steady flow of customers and small add-on sales, such as a salon or a car wash. Many small honest offers a day teach more than any course, and bigger sales feel calmer afterward.

## What to hand back

1. The user's recommendation list with the true "you don't need this" or "cheaper elsewhere" cases marked, and one honest line for each.
2. A prescription for each item: one-line benefit, exact use, and the daily habit it attaches to.
3. A ranked must-have to nice-to-have list, with what replaces each item if removed.
4. A payment step: the plain confirmation line, the ways to pay, and what to offer when the card is missing or payday is later.
5. One honest use of each persuasion principle that fits their business, and any current practice that crosses the line.

## Mistakes to call out

- Recommending against an item when the reason is not true.
- Listing an item only to look generous by removing it.
- Dodging a poor-fit item instead of saying so.
- Removing an item on a budget without saying what covers the gap.
- Reading out a long list with no instructions for use.
- Only one way to take payment.
- Treating "no wallet" as the problem when the buyer is unsure.
- Saying "it's policy" when it is not.
- Charging a card on file without a clear yes for that charge.
- A free trial that turns into a charge the buyer did not expect.
- Flattery, fake limits, or proof that is not real.
- Claiming it works when it could be shown working, or staging a best-case demo.

## Guardrails

- **True advice only.** "Cheaper elsewhere" and "you don't need it" must be true for this buyer.
- **Price and terms out loud before payment.** What, how much, and when it is charged. Each charge to a card on file needs clear consent.
- **Payment details are sensitive.** Take them only through your payment system. Do not write down or photograph card or bank details. Do not copy or keep ID unless the law requires it, and then store it safely. Rules on payment data and ID differ by place. Check local law.
- **Free trials and renewals.** State the length, the price after, the first charge date, and how to cancel, and get clear consent to recurring charges. "Free" must be free. Trial and auto-renewal rules differ by place. Check local law.
- **Delayed and dated payments** must be in writing and charged on the day stated. Payment plans can be regulated. Do not set someone up to pay what they cannot carry.
- **Demonstrations** must show a typical result.
- **Reviews, photos, and results** need the customer's permission and must be real and typical, or labeled if not. Health and income claims are regulated in many places.
- **Limits and deadlines** must be real.
- **Return figures** must be real, recent, and checkable, and never stated as a guaranteed return. This is not investment advice.
- **A clear no ends it.** These moves are not for wearing people down.
- **His numbers are his history.** Examples only.
- This is not legal, tax, or financial advice.

---

# FILE: parts/webinar-selling.md

# Webinar Selling: one pitch to many people

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on group pitches and replacing one-to-one sales chats (logged in SOURCES.md).

This part is for an owner who sells to a group through a live online session, and who spends hours answering the same questions in private messages. It gives the outline of the talk, the question block that follows the offer, and a way to price a private conversation. The rule that a pitch is given in full or not at all is in "Full pitch or no pitch" in `parts/objections-and-closes.md`. A short pitch to a warm room at your own event is in "Selling at your own event" in `parts/call-setup-and-opening.md`.

## Ask first

1. How long are your live sessions today, and how long before a viewer hears how you can help?
2. Who is watching: followers who already trust you, or strangers?
3. How many hours a week go on sales messages, and what do people ask?
4. Can people buy without talking to you? At what price?
5. Do you teach and pitch in the same session?
6. What real customer results can you show?

**No results yet?** Do not run the full outline with thin or borrowed proof. Get a few customers one to one first (`hormozi-leads`), or say openly that this is a first group and show a live demonstration instead.

## The 45-minute outline

For an owner running long, loose live sessions. Replace them with a tight talk of about 45 minutes, with slides. In order:

1. **The promise,** and why staying to the end is worth it.
2. **A short origin story** that earns the right to be heard.
3. **Old way, new way.** I did the usual thing. It failed. I found another way. Here is what changed, in results and in how life felt. Only if that is truly what happened.
4. **Other people's results,** chosen so each kind of buyer sees someone like them.
5. **The three biggest worries or false beliefs.** Each gets four beats: what people think, why that is off, what is true, and proof. Mix the proof: numbers, stories, a live demonstration.
6. **The offer.** Its pieces are built in `hormozi-offers`.
7. **The question block.** See below.

Rules:

- **Keep teaching sessions and pitching sessions separate.** This matches the deposit day and withdrawal day rule in "Full pitch or no pitch".
- **Say in the invitation that there will be an offer.** Deliver the promised teaching whether or not anyone buys.
- **Write it for strangers.** A pitch that assumes trust converts only existing fans. One written for cold viewers converts both.

Example: a dog trainer cuts a three-hour question session to 45 minutes. It has one promise (a calm walk in four weeks), her own story, five client clips, and three beliefs taken apart ("my dog is too old" is the first).

**How this sits with the short event pitch.** "Selling at your own event" says to keep the pitch to about a quarter of an hour. Both stand. A room that has spent a day with the host already has the story and the proof, so the pitch can be short. An online audience that may include strangers needs the whole outline.

His guess at how much a tighter structure would lift a guest's sales was a guess. Do not repeat it as a result.

## The question block

One-to-one sales chats mostly exist because the pitch left common questions open. The fix is to answer them in the pitch.

1. Collect every sales question ever asked in messages and on calls.
2. Sort them into themes. There are usually six to nine.
3. After the offer, answer them live, most common first. Show the question on screen, then answer it.
4. Keep going while people are still watching.

Example: a maths tutor lists 60 past questions and finds 7 themes. "What if my child refuses to do it?" goes first, because it is asked most.

**Run it every week.** Between launches, give this same session weekly. Give a short true answer to a simple question, the price included, then invite the person to the next session, with reminders if they agree to them. Someone ready to buy, or with a private or urgent matter, should not have to wait for it. The owner stops having the same chat a hundred times.

**Before hiring message setters,** check whether they would be covering for a missing pitch. With the weekly session in place, at most one person is needed to point people to it. Hiring setters is in `parts/sales-hiring-and-training.md`, and paying them is in `parts/sales-pay.md`.

The guest's report of how many message hours this saved is her own result.

If the session still does not sell, see the registrant phone calls under "R: Reinforce the decision" in `parts/sales-call.md`.

## A higher price to talk first

For an owner whom every buyer wants to speak to before paying.

1. Show two prices. The standard price is for buying without a call. The higher price includes a private conversation with the owner first.
2. Set the gap at about an hour of the owner's real rate.
3. Give the true reason: "I can't talk to everyone."
4. Pair it with a real bonus for buying during the live session.

**When not to use it.** Leave it out when buyers need a talk to know whether the product suits them, as with costly, health, legal, or money services. There, use "Free sales call, qualified on ability to pay" in `parts/call-setup-and-opening.md`. Anything a buyer must know before paying goes on the page for both prices.

Most people should choose to buy without the call. If many gladly pay the higher price, the base price is probably too low. Pricing questions go to `hormozi-offers`.

Example: a course costs 900 bought direct, or 1,150 with a private hour with the founder first.

His figures in this lesson are examples.

## What to hand back

1. The user's 45-minute outline, with a line for each of the seven parts.
2. The three beliefs, each in four beats, with the real proof for each.
3. Their past questions sorted into themes and ranked by how often each is asked.
4. A weekly session plan, and the reply that sends a message enquiry to it.
5. If wanted: the two prices, the gap, and the true reason in one sentence.

## Mistakes to call out

- Sessions that run for hours with no structure.
- Teaching and pitching mixed in one session.
- A pitch written for fans and shown to strangers.
- Proof that shows only one kind of buyer.
- Ending at the offer and answering the questions one by one in private messages afterwards.
- Hiring setters to cover for a pitch that leaves questions open.
- A "talk to me first" price whose stated reason is not true.

## Guardrails

- **Proof must be real and typical,** or labelled when it is not, and shown with the customer's permission. Income and health claims are regulated in many places.
- **Live-session bonuses and deadlines must be real.** If the bonus ends when the session ends, it ends. A session that is recorded is not presented as live. No made-up seat limits, countdowns that restart, or pop-ups of buyers who do not exist. If the offer will be back next week, do not say it is the last chance.
- **Both prices are shown clearly,** with what each includes. The reason for the higher one must be true.
- **Questions get true answers.** The question block is not for dodging hard ones. Put the hard ones in.
- **Reminders by message, text, or email** need consent in many places. Check local law.
- **Refund and cancellation terms** are shown before payment. Online sales carry cancellation rights in many places. Do not push anyone who says they cannot afford it.
- **A clear no ends it.** Pointing someone to the weekly session is an invitation, not a chase.
- **His numbers are his history.** Guest results in these lessons are their own reports. Examples only.
- This is not legal, tax, or financial advice.
