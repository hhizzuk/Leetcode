# 🟢 START HERE

Forget the big file for now.

**Do one lesson at a time. Each one takes about 15 minutes.**

After each lesson, close this file and say the answer **out loud**.

---

## 🧠 The one big idea

> **A network is like the mail system.**
>
> 📦 Data = a package
> 🏠 IP address = the house address
> 🚚 Router = the post office that decides where packages go next
> 💂 Firewall = a security guard who checks every package

Keep this picture in your head. Almost every answer comes back to it.

---

## Lesson 1: IP address and MAC address

- **IP address** = your **home address** (it can change if you move). Example: `192.168.1.10`
- **MAC address** = your **name** (it's built into the device and never changes)
- **ARP** = shouting *"Who lives at 192.168.1.1? Tell me your name!"*

**Say it out loud:**
> "An IP address finds a device on the network. A MAC address identifies the device on the local network. ARP connects the two."

✅ Done? Go to Lesson 2 later. Take a break first.

---

## Lesson 2: The OSI model (7 layers)

It's how a message gets packed up before sending, like layers of wrapping.

Memorize this sentence: **"Please Do Not Throw Sausage Pizza Away"** (bottom → top)

| # | Layer | One example |
|---|---|---|
| 1 | **P**hysical | cables |
| 2 | **D**ata Link | MAC address, switch |
| 3 | **N**etwork | IP address, router |
| 4 | **T**ransport | TCP / UDP |
| 5 | **S**ession | (rarely asked) |
| 6 | **P**resentation | encryption |
| 7 | **A**pplication | websites (HTTP), DNS |

**Say it out loud:**
> "Layer 1 is cables, layer 2 is MAC and switches, layer 3 is IP and routers, layer 4 is TCP and UDP, and layer 7 is apps like websites."

---

## Lesson 3: What happens when you type google.com?

**Only 5 steps:**

1. 📖 **DNS** = the phone book. It turns `google.com` into an IP address.
2. 🤝 **TCP handshake** = saying hello: *"Hi?" → "Hi, I hear you!" → "Great, let's talk."*
3. 🔒 **HTTPS / TLS** = locking the conversation so nobody can read it.
4. 🚚 **Routers** pass the package along, post office to post office.
5. 📄 **Google sends the webpage back.**

**Say it out loud** using those 5 steps.

---

## Lesson 4: TCP vs UDP

- **TCP** = 📞 **a phone call.** You connect first, and you know the other side heard you. (Websites, email)
- **UDP** = 📮 **a postcard.** You just send it. It's faster, but there's no guarantee it arrives. (Video calls, games, DNS)

**Say it out loud:**
> "TCP is reliable and connection-based, like a phone call. UDP is faster but has no guarantee, like a postcard."

---

## Lesson 5: Firewall and VPN

- **Firewall** = 💂 **a security guard with a list of rules.** *"This traffic is allowed. That one is blocked."*
- **VPN** = 🚇 **a private, locked tunnel** through the public internet. It lets people work from home as if they were in the office.

Fortinet's main product is a firewall called **FortiGate**. That's the one name to remember.

---

## Lesson 6: How to troubleshoot (they care about this MOST)

When they say *"A customer can't reach a website, what do you do?"*, give **4 steps:**

1. **Ask questions.** What broke? Who is affected? What changed?
2. **Start from the bottom.** Is the cable OK? → Is there an IP address? → Can I `ping` it? → Is the firewall blocking it?
3. **Find where it stops.** Look at the logs, or capture the traffic.
4. **Fix it, test it, and tell the customer.**

**Say it out loud:**
> "I'd gather information first, then check layer by layer from the bottom up, find where the traffic stops, fix it, and confirm with the customer."

💡 That one sentence answers a LOT of their questions.

---

## Lesson 7: Angry customer

**4 steps:**

1. 👂 **Listen** without interrupting.
2. 💛 **Show you understand:** *"I understand this is hurting your business."*
3. 📋 **Say what you'll do next and when.**
4. ✅ **Follow up like you promised.**

---

## Lesson 8: Your intro (write it ONCE, then practice it)

> "Hi, I'm Michelle. I studied ______.
> I like solving problems step by step and helping people.
> I want to grow in networking and security, and Fortinet is a leader in that, so this role is exciting to me."

---

## 🆘 If you don't know an answer

Say this. It's a GOOD answer:

> **"I'm not sure, but here's how I'd find out…"**

Then use the Lesson 6 steps. **Never make things up.** They mostly care how you think.

---

## ❓ Questions to ask at the end (pick 2)

1. "What does a typical day look like on this team?"
2. "What training do new engineers get?"
3. "What are the next steps?"

---

## 📅 Plan

| When | Do |
|---|---|
| Day 1 | Lessons 1 + 2 |
| Day 2 | Lessons 3 + 4 |
| Day 3 | Lessons 5 + 6 |
| Day 4 | Lessons 7 + 8, then say all the "say it out loud" lines |
| Day before | Read this page once. Test Teams + camera. Sleep. |

**That's all.** The big file is just for later, if you want more.
