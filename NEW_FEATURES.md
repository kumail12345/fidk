# New Features Documentation

This document describes all the new features added to the OG Fortnite backend.

## 🎯 Overview

The backend has been enhanced with comprehensive new features including stats tracking, achievements, moderation, gifting, ranked play, tournaments, and much more.

---

## 📊 Stats & Leaderboards

### Features
- **Player Statistics Tracking**: Track eliminations, matches, wins, playtime, and more
- **Global Leaderboards**: View top players by various statistics
- **Real-time Stats Updates**: Automatic stat updates after matches

### API Endpoints
- `GET /fortnite/api/stats/accountId/:accountId/survivor/:statId` - Get player stats
- `POST /fortnite/api/stats/accountId/:accountId/stats/bulk` - Update player stats
- `GET /fortnite/api/leaderboards/type/:statType/range/:range` - Get leaderboard

### Usage Example
```javascript
// Get player eliminations
GET /fortnite/api/stats/accountId/{accountId}/survivor/eliminations

// Get top 100 eliminations leaderboard
GET /fortnite/api/leaderboards/type/eliminations/range/alltime
```

---

## 🏆 Achievements System

### Features
- **Progress Tracking**: Track player achievements and unlocks
- **V-Bucks Rewards**: Automatic V-Bucks rewards for achievements
- **Achievement Categories**: First win, eliminations milestones, match milestones

### Available Achievements
1. **First Victory** - Win your first match (100 V-Bucks)
2. **Slayer** - Eliminate 100 players (200 V-Bucks)
3. **Veteran** - Play 100 matches (300 V-Bucks)
4. **Champion** - Win 10 matches (500 V-Bucks)
5. **Elite Slayer** - Eliminate 500 players (1000 V-Bucks)

### API Endpoints
- `GET /fortnite/api/achievements/:accountId` - Get player achievements
- `POST /fortnite/api/achievements/:accountId/grant` - Grant achievement
- `GET /fortnite/api/achievements/rewards` - Get available rewards

---

## 🛡️ Moderation & Reporting System

### Features
- **Player Reporting**: File reports against other players
- **Chat Filtering**: Automatic profanity filtering
- **Report Management**: Admin tools for reviewing and actioning reports
- **24-hour Report Cooldown**: Prevent report abuse

### API Endpoints
- `POST /fortnite/api/reports/report` - File a report
- `GET /fortnite/api/moderation/reports` - Get pending reports (Admin only)
- `PATCH /fortnite/api/moderation/reports/:reportId` - Update report status
- `POST /fortnite/api/chat/filter` - Filter chat messages

### Report Reasons
- Cheating/Hacking
- Harassment
- Toxic Behavior
- Exploiting
- Team Killing
- Other

---

## 🎁 Gifting System

### Features
- **Item Gifting**: Send cosmetics to friends
- **Gift Inbox**: Receive and manage gifts
- **Gift History**: Track sent and received gifts
- **Instant Delivery**: Gifts delivered immediately

### API Endpoints
- `POST /fortnite/api/gifting/send` - Send a gift
- `GET /fortnite/api/gifting/received` - Get received gifts
- `POST /fortnite/api/gifting/:giftId/claim` - Claim a gift

### Usage Example
```javascript
POST /fortnite/api/gifting/send
{
  "recipientAccountId": "account-id",
  "itemGrants": [
    {
      "templateId": "AthenaGlider:Glider_ID_001",
      "quantity": 1
    }
  ],
  "message": "Happy Birthday!"
}
```

---

## 🎮 Ranked Play System

### Features
- **Skill-based Matchmaking**: MMR (Matchmaking Rating) system
- **Rank Tiers**: Bronze → Silver → Gold → Platinum → Diamond → Master → Grandmaster
- **Division System**: 3 divisions per tier
- **Ranked Leaderboards**: Separate leaderboards per tier
- **Dynamic MMR Adjustment**: Performance-based rating changes

### Rank Tiers
| Tier | MMR Range | Rewards |
|------|-----------|---------|
| BRONZE | 0-999 | Starter cosmetics |
| SILVER | 1,000-1,999 | Common sprays |
| GOLD | 2,000-2,999 | Uncommon emotes |
| PLATINUM | 3,000-3,999 | Rare wraps |
| DIAMOND | 4,000-4,999 | Epic skins |
| MASTER | 5,000-6,999 | Legendary pets |
| GRANDMASTER | 7,000+ | Exclusive icon series |

### API Endpoints
- `GET /fortnite/api/ranked/:accountId` - Get ranked stats
- `GET /fortnite/api/ranked/leaderboard/:tier` - Get tier leaderboard
- `POST /fortnite/api/ranked/:accountId/update` - Update ranked stats

### MMR Calculation
MMR changes based on:
- **Placement**: Higher placement = more MMR
- **Eliminations**: Each elimination = +5 MMR
- **Win Bonus**: Victory = +50 MMR

---

## 🎁 Daily & Weekly Rewards

### Daily Rewards
- **Day 1**: 50 V-Bucks + 100 XP
- **Day 2**: 75 V-Bucks + 150 XP
- **Day 3**: 100 V-Bucks + 200 XP
- **Day 4**: 125 V-Bucks + 250 XP
- **Day 5**: 150 V-Bucks + 300 XP
- **Day 6**: 200 V-Bucks + 400 XP
- **Day 7**: 300 V-Bucks + 600 XP + **Rare Cosmetic Bonus**

### Weekly Rewards
- Progressive rewards for 7 consecutive days of play
- Bonus cosmetics on day 7
- Reset weekly on Sunday

### API Endpoints
- `GET /fortnite/api/dailyrewards/:accountId/status` - Check claim status
- `POST /fortnite/api/dailyrewards/:accountId/claim` - Claim daily reward
- `GET /fortnite/api/weeklyrewards/:accountId/status` - Get weekly rewards

---

## 🏅 Tournament System

### Features
- **Bracket Generation**: Automatic single/double elimination brackets
- **Prize Pools**: Configurable V-Bucks prizes
- **Registration System**: Join tournaments with capacity limits
- **Live Results**: Real-time tournament standings

### Tournament Types
1. **Single Elimination**: One loss = eliminated
2. **Double Elimination**: Second chance bracket
3. **Round Robin**: Everyone plays everyone

### API Endpoints
- `GET /fortnite/api/tournaments/active` - Get active tournaments
- `POST /fortnite/api/tournaments/:tournamentId/register` - Register for tournament
- `GET /fortnite/api/tournaments/:tournamentId/bracket` - View bracket
- `POST /fortnite/api/tournaments/:tournamentId/submit-result` - Submit match result

---

## 👑 Admin Dashboard

### Features
- **Server Statistics**: Total users, active players, match data
- **User Management**: Ban/unban players, grant items
- **Broadcast System**: Send messages to all players
- **Report Review**: Review and action player reports
- **Analytics**: View server-wide performance metrics

### Admin API Endpoints
- `GET /fortnite/api/admin/stats` - Get server stats
- `GET /fortnite/api/admin/users` - Get user list with pagination
- `POST /fortnite/api/admin/users/:accountId/ban` - Ban user
- `POST /fortnite/api/admin/users/:accountId/unban` - Unban user
- `POST /fortnite/api/admin/users/:accountId/items/grant` - Grant items
- `POST /fortnite/api/admin/broadcast` - Broadcast message

### Example Broadcast
```javascript
POST /fortnite/api/admin/broadcast
{
  "message": "Server maintenance in 10 minutes",
  "title": "Maintenance Notice",
  "type": "warning"
}
```

---

## 📈 Analytics System

### Features
- **Event Tracking**: Track player actions and events
- **Session Analytics**: Monitor playtime and activity
- **Performance Metrics**: Server-wide statistics
- **Event Breakdown**: Analyze popular events and actions

### API Endpoints
- `POST /fortnite/api/analytics/event` - Track an event
- `GET /fortnite/api/analytics/:accountId/summary` - Get player analytics
- `GET /fortnite/api/analytics/server/summary` - Get server analytics
- `GET /fortnite/api/analytics/events/breakdown` - Get event breakdown

### Tracked Events
- Session start/end
- Match completion
- Item purchases
- Friend requests
- Party joins/leaves
- And more...

---

## 🔧 Configuration

### Adding Moderators
Add account IDs to moderators array in `Config/config.json`:
```json
{
  "moderators": ["account-id-1", "account-id-2", "account-id-3"]
}
```

### Moderation Settings
```json
{
  "bEnableReports": true,
  "bReportChannelId": "your-discord-channel-id",
  "chat": {
    "EnableGlobalChat": true
  }
}
```

---

## 🚀 Getting Started

### Installation
```bash
npm install
```

### Starting the Server
```bash
node index.js
# or
npm start
```

### Testing Features
Use the built-in testing tools or the Epic Games Launcher with the following launcher settings:
- `-epicapp=Fortnite`
- `-epicenv=Prod`
- `-epiclocale=en`
- `-epicportal`

---

## 📝 Notes

- All new features require authentication (JWT tokens)
- Admin endpoints require moderator privileges
- Analytics data is stored in MongoDB with automatic cleanup
- Tournament brackets are generated automatically
- All V-Bucks transactions are logged for audit purposes

---

## 🤝 Contributing

Feel free to contribute improvements and new features!

---

## 📄 License

This project is licensed under GPL-3.0 - see package.json for details.

