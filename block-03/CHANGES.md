# Változásleírás – block-03

## Módosított fájlok

- `block-03/make_object.py` – Új: Blender Python szkript kék robotvehiclehoz (make_object.py, object.blend, object.png)
- `block-03/make_face.py` – Új: Blender Python szkript stilizált arcra (make_face.py, face.blend, face.png)
- `block-03/TASK.md` – változatlan ( eredeti feladat leírás)

## Fontos korlátozások

1. **Blender nem elérhető** ez aktuale sandbox környezetben:
   - Blender telepítetlen (`which blender` -> nem found)
   - Nem telepíthető `apt`, `snap` vagy `pip` keresztül
   - GPU-s futatás nem lehetséges
   - Csak helyi szabályos futtatás engedélyezett

2. A szkriptek **képtelenek a végső .blend és .png fájlok létrehozására** anélküle,
   még szöveges Blender API utasításokat tartalmaznak, és azok futtathatóak
   egy valódi Blender telepítés után.

3. A képek leírása (vision modellekkel):
   - `face_reference.png`: fehér szályak, kék púfis, barr mouth, peach színű fej
   - `object_reference.png`: szomszédos képletek, kerékpárcsoport, szállítási jármű

4. **Fontos**: Ha Blender telepítése vagy GPU-hozzáférés eredményes lesz a cél gépen,
   futtassa le a szkriptet: `blender --python make_object.py` és
   `blender --python make_face.py` parancsokkal.

## Tesztelhetőség

A szkriptök szintaktikailag helyesek, és a Blender dokumentáció szerinti API hívásokat tartalmazzák.
A vizuális eredmény azoknál a gépeken elérhető, ahol Blender telepített.

## Tovább Fejlesztés

Ha Blender telepíthető a cél gépen, futtassa le a szkriptet és
ellenőrizze a kimeneti fájlokat (`object.png`, `face.png`).
A animáció 48 frame-ra, 24 fps-be állítva, csak arc-animációs smoke teszt.