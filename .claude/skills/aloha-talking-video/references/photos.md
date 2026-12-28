# Real photos and logos

Kiak: "One rule I want you to use real insert photos or logos from internet." So no drawings, no generated pictures, no stock scene that pretends to be the real place.

## What to look for
- The real person, company, shop, product or place in the story first. Then the same kind of thing (a used bookshop in Japan), labelled if someone could take it for the real one: "ตัวอย่างประกาศรับพาร์ตไทม์ในญี่ปุ่น".
- The picture must show the word that is spoken at that second. 6 to 10 pictures for a minute of video, plus the logos that are named.
- At least 1080 px wide. A clear spot for the speaker's head at the bottom, no important face there.
- No private people in close-up, number plates, addresses or account numbers.

## Licences
| Fine | Not |
|---|---|
| CC0, public domain, CC BY, CC BY-SA (Kiak keeps these), Pexels, Unsplash, Pixabay | "NC", "ND", "editorial use only", Google Images, Pinterest, news sites, other people's posts |

CC BY and CC BY-SA need the author and licence in the post caption: `ภาพจาก Wikimedia Commons (ครอปภาพ): <names> (CC BY 2.0) / <names> (CC BY-SA 4.0)`. A logo may identify the company the story is about. It must never look like a partnership, and never compare ALOHA with that company.

## Getting them
Search many words at once, also in the language of the place:
```
bash kit.sh photos <edit folder> find "BOOKOFF store" "古本屋 店内" "Bookoff logo"
```
It lists name, size, licence and author from Wikimedia Commons, and marks what may not be used. Then get the chosen ones, each with a short name, and a sheet to look at:
```
bash kit.sh photos <edit folder> get 04_shop="BOOKOFF Nara Higashiyama store.jpg" 04_logo="Bookoff Corporation Logo.svg" working/sheet.jpg
```
The pictures go to `assets/`, their source to `assets/credits.json`. Look at the sheet before planning: a title says little about a picture.

A photo from another allowed site: let the person download it, then
```
bash kit.sh photos <edit folder> add 04_bag="<path to the file>" "<licence>" "<author>" <page address>
```
