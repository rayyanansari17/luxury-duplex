// Receives the enquiry form and emails it to you, with the floor plan attached.
// Nothing is stored and no public link to the plan is ever created.
// Vercel > Project > Settings > Environment Variables:  RESEND_API_KEY, LEAD_TO, LEAD_FROM
const esc = s => String(s ?? "").slice(0, 500).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const MAX = 4 * 1024 * 1024, TYPES = ["application/pdf", "image/jpeg", "image/png"];
const isReal = b => (b[0] === 0x25 && b[1] === 0x50) || (b[0] === 0xff && b[1] === 0xd8) || (b[0] === 0x89 && b[1] === 0x50); // PDF, JPG, PNG
export async function POST(request) {
  const { RESEND_API_KEY, LEAD_TO, LEAD_FROM } = process.env;
  if (!RESEND_API_KEY || !LEAD_TO || !LEAD_FROM) return Response.json({ error: "not configured" }, { status: 503 });
  let form; try { form = await request.formData(); } catch { return Response.json({ error: "bad form" }, { status: 400 }); }
  if (form.get("website")) return Response.json({ ok: true });
  const f = k => String(form.get(k) ?? "").trim();
  if (f("name").length < 2 || f("phone").replace(/\D/g, "").length < 8 || !f("type") || f("location").length < 2) return Response.json({ error: "missing fields" }, { status: 422 });
  const attachments = [], file = form.get("file");
  if (file && typeof file === "object" && file.size) {
    const buf = Buffer.from(await file.arrayBuffer());
    if (file.size > MAX || !TYPES.includes(file.type) || !isReal(buf)) return Response.json({ error: "file not accepted" }, { status: 415 });
    attachments.push({ filename: file.name.replace(/[^\w. -]/g, "_").slice(-80), content: buf.toString("base64") });
  }
  const rows = [["Name", "name"], ["Phone", "phone"], ["Project", "type"], ["Service", "service"], ["Location", "location"], ["Area (sq ft)", "area"], ["Floor plan ready", "plan"], ["Prefers", "via"], ["Came from", "source"]];
  const html = `<table cellpadding="8">${rows.map(([l, k]) => `<tr><td><b>${l}</b></td><td>${esc(f(k))}</td></tr>`).join("")}</table>`;
  const r = await fetch("https://api.resend.com/emails", { method: "POST", headers: { Authorization: `Bearer ${RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: LEAD_FROM, to: LEAD_TO.split(","), subject: `New enquiry: ${f("type").slice(0, 60)}, ${f("location").slice(0, 60)}`.replace(/[\r\n]/g, " "), html, attachments }) });
  return r.ok ? Response.json({ ok: true }) : Response.json({ error: "email failed" }, { status: 502 });
}
