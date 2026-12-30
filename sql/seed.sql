-- Script d'alimentation : données réelles, consultées le 2026-12-24 (URL de la source sur chaque ligne)

INSERT INTO entreprises (id, nom, pays, ville, date_creation, pdg, source_url, date_consultation) VALUES
(1, 'OpenAI',     'États-Unis', 'San Francisco', '2015-12-08', 'Sam Altman',    'https://en.wikipedia.org/wiki/OpenAI',     '2026-12-24'),
(2, 'Anthropic',  'États-Unis', 'San Francisco', '2021-01-26', 'Dario Amodei',  'https://en.wikipedia.org/wiki/Anthropic',  '2026-12-24'),
(3, 'Google',     'États-Unis', 'Mountain View', '1998-09-04', 'Sundar Pichai', 'https://en.wikipedia.org/wiki/Google',     '2026-12-24'),
(4, 'DeepSeek',   'Chine',      'Hangzhou',      '2023-07-17', 'Liang Wenfeng', 'https://en.wikipedia.org/wiki/DeepSeek',   '2026-12-24'),
(5, 'Mistral AI', 'France',     'Paris',         '2023-04-28', 'Arthur Mensch', 'https://en.wikipedia.org/wiki/Mistral_AI', '2026-12-24');

INSERT INTO modeles (id, entreprise_id, nom, date_sortie, contexte_tokens, poids_ouverts, statut, source_url, source_date_url, date_consultation) VALUES
-- OpenAI
(1,  1, 'GPT-6.3 Astra',         '2026-12-11', 1050000, 0, 'actif',    'https://developers.openai.com/api/docs/models', 'https://developers.openai.com/api/docs/changelog', '2026-12-24'),
(2,  1, 'GPT-6.2 Sol',           '2026-11-17', 1050000, 0, 'actif',    'https://developers.openai.com/api/docs/models', 'https://developers.openai.com/api/docs/changelog', '2026-12-24'),
(3,  1, 'GPT-6.1 Terra',         '2026-10-26', 1050000, 0, 'actif',    'https://developers.openai.com/api/docs/models', 'https://developers.openai.com/api/docs/changelog', '2026-12-24'),
(4,  1, 'GPT-6 Luna',            '2026-09-22', 1050000, 0, 'actif',    'https://developers.openai.com/api/docs/models', 'https://developers.openai.com/api/docs/changelog', '2026-12-24'),
(5,  1, 'GPT-4o',                '2024-05-13', 128000,  0, 'deprecie', 'https://developers.openai.com/api/docs/models/gpt-4o', 'https://developers.openai.com/api/docs/changelog', '2026-12-24'),
-- Anthropic
(6,  2, 'Claude Fable 5.2',      '2026-11-09', 1000000, 0, 'actif',    'https://platform.claude.com/docs/en/models/overview', 'https://platform.claude.com/docs/en/release-notes/overview', '2026-12-24'),
(7,  2, 'Claude Opus 5.6',       '2026-12-21', 1000000, 0, 'actif',    'https://platform.claude.com/docs/en/models/overview', 'https://platform.claude.com/docs/en/release-notes/overview', '2026-12-24'),
(8,  2, 'Claude Sonnet 5.6',     '2026-12-21', 1000000, 0, 'actif',    'https://platform.claude.com/docs/en/models/overview', 'https://platform.claude.com/docs/en/release-notes/overview', '2026-12-24'),
(9,  2, 'Claude Haiku 5.5',      '2026-10-07', 1000000, 0, 'actif',    'https://platform.claude.com/docs/en/models/overview', 'https://platform.claude.com/docs/en/release-notes/overview', '2026-12-24'),
(10, 2, 'Claude Haiku 4.5',      '2025-10-15', 200000,  0, 'actif',    'https://platform.claude.com/docs/en/models/overview', 'https://platform.claude.com/docs/en/release-notes/overview', '2026-12-24'),
-- Google
(11, 3, 'Gemini 4 Carbon',       '2026-11-10', 1000000, 0, 'actif',    'https://aistudio.google.com/docs/models', 'https://aistudio.google.com/docs/changelog', '2026-12-24'),
(12, 3, 'Gemini 4 Neon',         '2026-11-18', 1000000, 0, 'actif',    'https://aistudio.google.com/docs/models', 'https://aistudio.google.com/docs/changelog', '2026-12-24'),
(13, 3, 'Gemini 3.5 Flash-Lite', '2026-07-21', 1048576, 0, 'actif',    'https://aistudio.google.com/docs/models/gemini-3.5-flash-lite', 'https://aistudio.google.com/docs/changelog', '2026-12-24'),
(14, 3, 'Gemini 3.1 Pro',        '2026-02-19', 1048576, 0, 'preview',  'https://aistudio.google.com/docs/models/gemini-3.1-pro-preview', 'https://aistudio.google.com/docs/changelog', '2026-12-24'),
-- DeepSeek (poids ouverts : licence MIT sur huggingface.co/deepseek-ai)
(15, 4, 'DeepSeek V4.1 Flash',   '2026-09-10', 1000000, 1, 'actif',    'https://api-docs.deepseek.com/quick_start/pricing', 'https://api-docs.deepseek.com/updates', '2026-12-24'),
(16, 4, 'DeepSeek V4 Pro',       '2026-08-13', 1000000, 1, 'actif',    'https://api-docs.deepseek.com/quick_start/pricing', 'https://api-docs.deepseek.com/updates', '2026-12-24'),
-- Mistral AI (Mistral Large 4 : date de la préversion publique)
(17, 5, 'Mistral Large 4',       '2026-10-06', 1000000, 1, 'actif',    'https://docs.mistral.ai/models/mistral-large-4-0', 'https://docs.mistral.ai/getting-started/changelog/', '2026-12-24'),
(18, 5, 'Mistral Small 4',       '2026-03-16', 256000,  1, 'actif',    'https://docs.mistral.ai/models/mistral-small-4-0-26-03', 'https://docs.mistral.ai/getting-started/changelog/', '2026-12-24');

INSERT INTO tarifs (id, modele_id, type_tarif, prix_entree_usd, prix_sortie_usd, source_url, date_consultation) VALUES
-- OpenAI
(1,  1,  'standard',       8.00, 40.00, 'https://developers.openai.com/api/docs/pricing', '2026-12-24'),
(2,  2,  'standard',       2.00, 10.00, 'https://developers.openai.com/api/docs/pricing', '2026-12-24'),
(3,  3,  'standard',       1.00, 5.00,  'https://developers.openai.com/api/docs/pricing', '2026-12-24'),
(4,  4,  'standard',       0.10, 0.50,  'https://developers.openai.com/api/docs/pricing', '2026-12-24'),
(5,  4,  'contexte_long',  0.20, 0.75,  'https://developers.openai.com/api/docs/pricing', '2026-12-24'),  -- plus de 272 000 tokens
(6,  5,  'standard',       2.50, 10.00, 'https://developers.openai.com/api/docs/pricing', '2026-12-24'),
-- Anthropic
(7,  6,  'standard',       8.00, 40.00, 'https://platform.claude.com/docs/en/about-claude/pricing', '2026-12-24'),
(8,  7,  'standard',       4.00, 20.00, 'https://platform.claude.com/docs/en/about-claude/pricing', '2026-12-24'),
(9,  8,  'standard',       2.00, 10.00, 'https://platform.claude.com/docs/en/about-claude/pricing', '2026-12-24'),
(10, 9,  'standard',       0.10, 0.50,  'https://platform.claude.com/docs/en/about-claude/pricing', '2026-12-24'),
(11, 9,  'contexte_long',  0.50, 2.50,  'https://platform.claude.com/docs/en/about-claude/pricing', '2026-12-24'),  -- plus de 100 000 tokens
(12, 10, 'standard',       1.00, 5.00,  'https://platform.claude.com/docs/en/about-claude/pricing', '2026-12-24'),
-- Google
(13, 11, 'standard',       4.00, 20.00, 'https://aistudio.google.com/docs/pricing', '2026-12-24'),
(14, 12, 'standard',       3.00, 15.00, 'https://aistudio.google.com/docs/pricing', '2026-12-24'),
(15, 13, 'standard',       0.30, 2.50,  'https://aistudio.google.com/docs/models/gemini-3.5-flash-lite', '2026-12-24'),
(16, 14, 'standard',       2.00, 12.00, 'https://aistudio.google.com/docs/models/gemini-3.1-pro-preview', '2026-12-24'),
(17, 14, 'contexte_long',  4.00, 18.00, 'https://aistudio.google.com/docs/models/gemini-3.1-pro-preview', '2026-12-24'),  -- plus de 200 000 tokens
-- DeepSeek (standard = heures pleines)
(18, 15, 'standard',       0.30, 1.20,  'https://api-docs.deepseek.com/quick_start/pricing', '2026-12-24'),
(19, 15, 'heures_creuses', 0.15, 0.60,  'https://api-docs.deepseek.com/quick_start/pricing', '2026-12-24'),
(20, 16, 'standard',       1.32, 3.96,  'https://api-docs.deepseek.com/quick_start/pricing', '2026-12-24'),
(21, 16, 'heures_creuses', 0.66, 1.98,  'https://api-docs.deepseek.com/quick_start/pricing', '2026-12-24'),
-- Mistral AI
(22, 17, 'standard',       0.70, 2.10,  'https://docs.mistral.ai/inference/pricing', '2026-12-24'),
(23, 18, 'standard',       0.15, 0.60,  'https://docs.mistral.ai/inference/pricing', '2026-12-24');
