/**
 * Demo-inbox helpers for filming. Use ONLY in the demo Gmail account.
 *
 * seedDemoInbox()  puts realistic, fictional emails into this inbox as unread. They are inserted
 *                  directly into the mailbox (Gmail API messages.insert): nothing is sent, and no
 *                  one receives anything. All senders use example.com, a domain reserved for examples.
 * resetDemo()      for a retake: removes the triage labels, marks the seeded emails unread again,
 *                  and deletes only the drafts this agent created.
 */

const DEMO_EMAILS = [
  // Reply now: client / lead waiting, money or a deadline
  { from: 'Priya Raman <priya@northwind-studio.example.com>', subject: 'Homepage copy - need it by Thursday?',
    body: 'Hi,\n\nQuick check: are we still on for the homepage copy by Thursday? The developer starts on Friday and needs the final text.\n\nIf Thursday is tight, tell me today so I can move him.\n\nThanks,\nPriya' },
  { from: 'Marco Bellini <marco@bellini-coffee.example.com>', subject: 'Quote for a small website?',
    body: 'Hello,\n\nA friend recommended you. We run two coffee shops and need a simple site: menu, opening hours, a contact form.\n\nCould you send a rough price and how long it would take?\n\nBest,\nMarco' },
  { from: 'Accounts <accounts@harbor-logistics.example.com>', subject: 'Invoice #1042 - missing PO number',
    body: 'Hi,\n\nWe can\'t process invoice #1042 without our PO number on it. Could you reissue it with PO 7731? Payment runs close on the 20th.\n\nRegards,\nHarbor Logistics Accounts' },
  { from: 'Dana Kim <dana@kim-legal.example.com>', subject: 'Re: contract changes',
    body: 'Hi,\n\nI\'ve looked at your changes to section 4. Two questions before I can sign:\n1. Does the revision limit apply per page or for the whole project?\n2. Can the final payment be split into two?\n\nDana' },

  // Later: useful, nobody blocked
  { from: 'Sam Ortiz <sam@ortiz-design.example.com>', subject: 'Thought you\'d like this article',
    body: 'Hey,\n\nSaw this write-up on pricing freelance retainers and thought of our chat last month. No rush, just worth a read when you have a minute.\n\nSam' },
  { from: 'Indie Makers Meetup <events@indiemakers.example.com>', subject: 'Call for talks: March meetup',
    body: 'Hi,\n\nWe\'re looking for 3 short talks for the March meetup. If you\'ve built something with AI agents, we\'d love to hear about it. Submissions are open until February 15.\n\nThe Indie Makers team' },
  { from: 'Lena Fischer <lena@fischer-photo.example.com>', subject: 'Coffee sometime next month?',
    body: 'Hi!\n\nI\'m back in town next month. Would be nice to catch up and hear what you\'re working on. No plans yet, just putting it out there.\n\nLena' },

  // Ignore: newsletters, receipts, notifications
  { from: 'The Weekly Build <newsletter@weeklybuild.example.com>', subject: 'This week: 12 tools we tried',
    body: 'You\'re receiving this because you subscribed to The Weekly Build.\n\nThis week we tried 12 tools so you don\'t have to...\n\nUnsubscribe | Manage preferences' },
  { from: 'CloudHost Billing <no-reply@cloudhost.example.com>', subject: 'Your receipt for December',
    body: 'Thanks for your payment.\n\nPlan: Starter\nAmount: 5.00 USD\nThis is an automated message. Please do not reply.' },
  { from: 'CodeShelf <notifications@codeshelf.example.com>', subject: '[portfolio-site] Build passed',
    body: 'Build #318 for portfolio-site passed on main.\n\nYou are receiving this because you are watching this repository.' },

  // Borderline on purpose: automated-looking, but it is a client's money question
  { from: 'Northwind Studio via Invoicely <billing@invoicely.example.com>', subject: 'Payment question on your invoice',
    body: 'Priya Raman (Northwind Studio) left a question on invoice #1039:\n\n"Can we pay the second half next month instead? Cash is tight until the 5th."\n\nReply directly to this email to answer Priya.\nThis message was sent by Invoicely on behalf of Northwind Studio.' }
];

function seedDemoInbox() {
  const me = Session.getActiveUser().getEmail();
  const ids = [];
  DEMO_EMAILS.forEach((e, i) => {
    const date = new Date(Date.now() - (DEMO_EMAILS.length - i) * 37 * 60 * 1000);  // spread over the night
    const raw = [
      'From: ' + e.from,
      'To: ' + me,
      'Subject: ' + e.subject,
      'Date: ' + date.toUTCString(),
      'Message-ID: <demo-' + Date.now() + '-' + i + '@demo.example.com>',
      'MIME-Version: 1.0',
      'Content-Type: text/plain; charset=UTF-8',
      '',
      e.body
    ].join('\r\n');
    const msg = Gmail.Users.Messages.insert(
      { raw: Utilities.base64EncodeWebSafe(raw), labelIds: ['INBOX', 'UNREAD'] },
      'me', null, { internalDateSource: 'dateHeader' });
    ids.push(msg.id);
  });
  const p = PropertiesService.getScriptProperties();
  const all = JSON.parse(p.getProperty('DEMO_MESSAGE_IDS') || '[]').concat(ids);   // keep earlier batches
  p.setProperty('DEMO_MESSAGE_IDS', JSON.stringify(all.slice(-200)));
  console.log('Seeded ' + ids.length + ' demo emails into ' + me + '. Nothing was sent.');
}

function resetDemo() {
  const p = PropertiesService.getScriptProperties();
  const labelIds = Object.values(ensureLabels_());
  JSON.parse(p.getProperty('DEMO_MESSAGE_IDS') || '[]').forEach(id => {
    try { Gmail.Users.Messages.modify({ removeLabelIds: labelIds, addLabelIds: ['UNREAD'] }, 'me', id); }
    catch (err) { console.warn('Message ' + id + ' not found (already deleted?)'); }
  });
  let removed = 0;
  JSON.parse(p.getProperty('AGENT_DRAFT_IDS') || '[]').forEach(id => {
    try { Gmail.Users.Drafts.remove('me', id); removed++; }
    catch (err) { /* already sent by you, or deleted */ }
  });
  p.setProperty('AGENT_DRAFT_IDS', '[]');
  console.log('Reset: labels cleared, demo emails unread again, ' + removed + ' agent draft(s) removed.');
}
