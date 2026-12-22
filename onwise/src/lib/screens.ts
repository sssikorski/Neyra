// Screens from the OnWise Light prototype. Each has a real screenshot at public/screens/<id>.webp
// (660x1428) and public/screens/dark/<id>.webp. Alts and status-bar colors live in src/content/app.json.
export type ScreenId =
  | 'chats' | 'team' | 'people' | 'companies' | 'calls' | 'profile'
  | 'ceo' | 'clientx' | 'deal' | 'promises' | 'decisions' | 'discover' | 'office' | 'gpt';
