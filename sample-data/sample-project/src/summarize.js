// Harbor Lane Supplies: order email summaries (made up example)
const anthropicApiKey = "sk-ant-EXAMPLE-NOT-A-REAL-KEY";

// Safe: read from settings, never written here.
const safe = process.env.ANTHROPIC_API_KEY;

module.exports = { summarize: (text) => text.slice(0, 80) };
