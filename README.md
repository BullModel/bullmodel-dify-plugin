# BullModel Plugin for Dify

Use **240+ AI models** (Claude, GPT, Gemini, DeepSeek, Grok, Qwen, Llama) inside Dify workflows, chatflows, and agents through one OpenAI-compatible BullModel API key (`https://api.bullmodel.com/v1`).

## Features

- **Unified API Gateway**: Calls BullModel's documented `https://api.bullmodel.com/v1` endpoint with streaming, structured JSON schema output, vision, reasoning, and tool calling support where enabled per model.
- **Predefined + Custom Models**: Ships curated predefined manifests matching live BullModel model IDs and supports custom model IDs via Dify's customizable model configuration.
- **Minimal Runtime & Zero Telemetry**: Pure `OAICompatLargeLanguageModel` adapter with zero tracking, zero local logging of prompts, and encrypted credential handling via Dify.

## Setup Instructions

1. Register or sign in at [BullModel Console](https://www.bullmodel.com/console/sign-in) and create an API key.
2. In Dify, open **Settings -> Model Provider** and install **BullModel** (from the Dify Marketplace or by uploading `bullmodel-1.0.0.difypkg`).
3. Click **Setup** on the BullModel provider card and enter your BullModel API key.
4. Select any predefined model or add custom model IDs listed on https://www.bullmodel.com/compare/.

## Connection Requirements

- Outbound HTTPS (`443`) connectivity from your Dify plugin daemon to `https://api.bullmodel.com/v1`.
- Valid BullModel API key (`Bearer` authentication).

## Source Repository & Contact

- **Source Repository**: https://github.com/BullModel/bullmodel-dify-plugin
- **Issues & Support**: https://github.com/BullModel/bullmodel-dify-plugin/issues
- **Email Contact**: support@bullmodel.com
- **Privacy Policy**: [PRIVACY.md](PRIVACY.md) and https://www.bullmodel.com/privacy/
