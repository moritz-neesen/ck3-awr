# Research: Islamic realms at 1066.9.15 and their historical governance

Status: researched on 2026-10-24. Purpose: decide which realms start as Diwan (`iqta_government`) via title history (plan B).

## 1. Independent Islamic realms of kingdom rank and up (vanilla history, 1066.9.15)

Computed from `game/history/titles` and `game/history/characters` (script, not in-game). "Diwan now" = what the
current Diwan game-start conversion (`iqta_game_start_adopt`) does: independent + Clan + kingdom or higher.

| Realm | Ruler (ID) | Primary title | Counties | Faith | Government | Diwan now |
|---|---|---|---|---|---|---|
| Great Seljuks | Alp Arslan (3040) | e_persia | 152 | Sunni (Hanafi) | Clan | yes |
| Fatimids | al-Mustansir (3096) | k_egypt | 51 | Shia (Ismaili) | Clan | yes |
| Ghaznavids | Ibrahim (144133) | k_kabulistan | 33 | Sunni (Hanafi) | not set in history; test | probably |
| Almoravids | Abu Bakr ibn Umar (3853) | k_maghreb | 29 | Sunni (Maliki) | Clan | yes |
| Eastern Karakhanids | Mahmud Togrul (144107) | k_zhetysu | 27 | Sunni (Hanafi) | Nomad | no |
| Western Karakhanids | Ibrahim (3014) | k_transoxiana | 16 | Sunni (Hanafi) | Clan | yes |
| Volga Bulgaria | Akhad Moskha (3504) | k_volga_bulgaria | 15 | Sunni (Shafii) | Clan | yes |
| Soomras of Sindh | Bhoongar (188351) | k_sindh | 7 | Shia (Ismaili) | Clan | yes |
| Zirids | Tamim (20825) | k_africa | 3 | Sunni (Shafii) | Clan | yes |

Duchy-rank independents (not affected by Diwan): the taifas (Toledo, Badajoz, Sevilla, Granada, Zaragoza/Aragon,
Murcia, Mallorca, Cordoba republic), the Hammadids (d_bejaia), Bedouin tribes of Arabia and Ifriqiya, Shirvan,
Yemen (Sulayhids d_taizz, Zaydis d_sanaa), Bahrain, Badakhshan, the Swahili coast, Takrur, Kawkaw, Manding.

**Correction:** the Diwan game-start conversion affects 7–8 realms, not only the Fatimids and Seljuks.
The quarterly check (`iqta_clan_realm_becomes_iqta`) also converts them later if they are not at war.

### Vassals of the two big realms (direct vassals, 1066.9.15)
- **Seljuks (33):** Seljuk princes with appanages (Malik-Shah k_khorasan, Qawurd d_kirman, d_merv, d_herat,
  d_sistan, d_khorezm, d_khuzestan, d_tabaristan, d_khuttal); local dynasties (Marwanids d_diyarbakr,
  Mirdasids d_aleppo, Mazyadids d_kufa (Ismaili!), Rawwadids d_azerbaijan, Kurds in Fars, Isfahan and Kermanshah);
  the Abbasid caliph (d_baghdad, d_sunni); Turkmen (d_uzboy, tribal).
- **Fatimids (14):** Nizar (d_palestine), his brothers al-Majid (d_alexandria) and al-Mustali (c_al-buhaira),
  Haydar (d_damascus), d_medina, small Egyptian and Levantine counts, the Coptic and Samaritan heads.
  Many counts are Sunni, so the Diwan faith rule does not convert them.

## 2. Historical governance

| Realm | Central control | Hereditary? | Fit for Diwan |
|---|---|---|---|
| Great Seljuks | Strong under Alp Arslan and Malik-Shah: Persian bureaucracy of vizier Nizam al-Mulk, iqta to amirs. Iqta was in theory revocable and the land "belongs to the Sultan". But the empire was also a "family federation": princes held semi-autonomous appanages. Control was strong in conquered core lands, weak in border lands. After 1092 it split into branches (Rum, Kerman, Syria, Khorasan); atabegs became "only nominally" subject. | Iqta: no in theory, yes in practice later. Family appanages: yes. | Good, with Seljuk princes as a special case |
| Fatimids | Strong central bureaucracy (diwans) in Egypt; governors appointed and recalled from Cairo. Syria was loose: local dynasties (Mirdasids, Jarrahids) and Bedouin tribes, kept by deals and marriages. In 1066 the state was in crisis: army factions fought in Cairo, the vizierate changed hands "over thirty times between 1063–1067". After 1073 Badr al-Jamali restored control with 23 provinces and "generalized the use of iqta" for soldiers; iqta holders had no administrative powers. | No for governors; yes for local Syrian dynasties | Good for Egypt; Syria mixed |
| Ghaznavids | Persian bureaucracy from the Samanids, Turkic ghulam army, appointed governors. Strong under Mahmud, weak after 1040. Ibrahim (from 1058) "re-established a truncated empire on a firmer basis". | Dynasty yes, governors no | Good |
| Almoravids | Tribal (Lamtuna Berbers) and religious movement. Rule through relatives: Abu Bakr made his cousin Yusuf ibn Tashfin viceroy of the north, then could not remove him. No real bureaucracy yet. | Yes (family) | Poor: Clan fits |
| Karakhanids | Appanage system: land grants to members of the ruling clan; bipartite khanate (split c. 1042); persistent infighting; weak central control. | Yes (clan) | Poor: Clan fits |
| Zirids | After the Banu Hilal invasion (1057), rule "limited to a coastal strip around Mahdia". | Yes | Poor |
| Taifas | Hereditary dynasties from the governors and factions of the Córdoba caliphate; constant wars; tribute (parias) to Castile-León. | Yes | Not affected (duchies) |
| Volga Bulgaria, Sindh | Little data found. | — | Clan (default) |

## 3. Consequences for plan B (proposal)
1. Diwan via history only for the **Great Seljuks, Fatimids and Ghaznavids** (bureaucratic states).
2. All other realms stay Clan. Then the quarterly conversion must not convert them either (decision needed:
   remove it, or keep it only for realms that are not Clan by history, for example by a game rule or a flag).
3. Seljuks: non-Seljuk amirs of the core become governors; Seljuk princes keep appanages as Clan vassals or become
   governors with hereditary rule (decision needed); local dynasties (Marwanids, Mirdasids, Mazyadids, Abbasids) stay Clan.
4. Fatimids: Egyptian and Ismaili Syrian holders become governors; Sunni locals stay Clan.
5. Nizar: historically never a governor (a prince; he revolted in Alexandria in 1094–95 with its governor Aftakin
   against al-Afdal and al-Mustali, and lost). A governorship of Palestine is fiction, but plausible. His brothers
   al-Majid and al-Mustali are in game: a hook for the succession conflict.

## Sources
- [Iqta (Wikipedia)](https://en.wikipedia.org/wiki/Iqta%27)
- [Seljuq Empire (Military Wiki)](https://military-history.fandom.com/wiki/Seljuq_Empire)
- [Anushtakin al-Dizbari (Wikipedia)](https://en.wikipedia.org/wiki/Anushtakin_al-Dizbari)
- [Badr al-Jamali (Wikipedia)](https://en.wikipedia.org/wiki/Badr_al-Jamali)
- [Fatimid army (Wikipedia)](https://en.wikipedia.org/wiki/Fatimid_army)
- [Nizar ibn al-Mustansir (Wikipedia)](https://en.wikipedia.org/wiki/Nizar_ibn_al-Mustansir)
- [Ghaznavids (Wikipedia)](https://en.wikipedia.org/wiki/Ghaznavids)
- [Almoravids (New World Encyclopedia)](https://www.newworldencyclopedia.org/entry/Almoravids)
- [Qarakhanid government (Humanities Institute, PDF)](https://humanitiesinstitute.org/__static/3729208acac742936c0d529b666dc03e/qarakhanid-government(3).pdf?dl=1)
- [Hilalian invasion of Ifriqiya (Wikipedia)](https://en.wikipedia.org/wiki/Hilalian_invasion_of_Ifriqiya)
- [Taifa (Wikipedia)](https://en.wikipedia.org/wiki/Taifa)
