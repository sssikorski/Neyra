// Screens from the OnWise Light prototype. Each has a real screenshot at public/screens/<id>.webp
// (780x1688, the prototype at 2x). Alts and status-bar colors live in src/content/app.json.
export type ScreenId =
  | 'chats' | 'team' | 'people' | 'companies' | 'calls' | 'profile'
  | 'ceo' | 'clientx' | 'deal' | 'promises' | 'decisions' | 'discover' | 'office' | 'gpt';
