# Plans — provisional, built from the zones done so far (session 1). Rebuild when more zones exist.
DAILY = [0, 1, 2, 3, 4, 5, 6]

def W(id, name, color, stops, summary, when, days='Daily', dset=DAILY):
    return dict(id=id, name=name, color=color, days=days, dset=dset, when=when, summary=summary, stops=stops)

PLANS = [
 dict(id='d1', name='1 day', short='1 day',
      note='Two walks: morning and afternoon. Provisional — built from the centre and Testaccio only.',
      routes=[
       W('d1a', 'Morning: Trevi, Pantheon, Navona', '#e6194b', ['trevi', 'sant-ignazio', 'pantheon', 'san-luigi', 'navona', 'campo-fiori'],
         "Trevi before the crowds, Pozzo's fake dome, the Pantheon, Caravaggio's Matthew, Piazza Navona and Giordano Bruno's square.",
         'Trevi at 9:00 (€2 basin ticket), Pantheon booked for about 10:30.'),
       W('d1b', 'Afternoon: Capitol, Forum, Colosseum', '#3cb44b', ['vittoriano', 'campidoglio', 'divus-julius', 'colosseum'],
         "The Vittoriano terraces, Michelangelo's square, the Forum and the altar of Caesar's pyre, the Colosseum.",
         'Colosseum slot booked for about 14:30; winter closing 16:30.')],
      flavours=[
       dict(id='uncommon', name='Uncommon', note='Bones, scars and reading rooms; few famous names.', routes=[
        W('u1a', 'Morning: bones and hearts', '#911eb4', ['capuchin-crypt', 'via-rasella', 'papal-hearts', 'galleria-sciarra', 'casanatense', 'minerva'],
          'The Capuchin bone chapels, the bullet holes of 1944, 22 papal hearts, an art-nouveau courtyard, a free baroque library, Galileo\'s church.',
          'Weekday (Casanatense); crypt opens 9:30.', 'Mon–Fri', [1, 2, 3, 4, 5]),
        W('u1b', 'Afternoon: skulls, illusions and the Ghetto', '#42d4f4', ['orazione-morte', 'galleria-spada', 'argentina', 'via-caetani', 'portico-ottavia', 'san-bartolomeo'],
          "The church of the unclaimed dead, Borromini's fake corridor, Caesar's temples, the Moro plaque, the 1943 round-up, the last flood mark.",
          'Not Tuesday (Spada) or Monday (Argentina); Orazione e Morte from 16:00, so do it last if needed.', 'Wed–Sat', [3, 4, 5, 6])]),
       dict(id='tosee', name='To see', note='Buildings to look at: from Augustus to rationalism.', routes=[
        W('s1a', 'Morning: Augustus to Borromini', '#f58231', ['ara-pacis', 'augusto-imperatore', 'montecitorio', 'pantheon', 'sant-ivo'],
          "Meier's Ara Pacis, the regime's Augustan square, the sundial obelisk, the Pantheon and Borromini's spiral.",
          'Morning; Sant\'Ivo courtyard on weekdays.'),
        W('s1b', 'Afternoon: rationalist Rome by the Pyramid', '#9a6324', ['poste-aventino', 'piramide', 'porta-san-paolo', 'cimitero-acattolico', 'mattatoio'],
          "Libera's post office, the Pyramid, the Ostian gate, the poets' cemetery and the iron slaughterhouse.",
          'Metro B to Piramide; post office to 19:05 weekdays; cemetery to 16:30.')]),
       dict(id='story', name='Story', note='Exact places where things happened.', routes=[
        W('st1a', 'Morning: power and violence in the centre', '#c62828', ['palazzo-venezia', 'via-caetani', 'argentina', 'campo-fiori', 'pasquino'],
          "Mussolini's balcony, the Moro plaque, the place of Caesar's murder, Bruno's pyre, the statue that mocked popes.",
          'Any morning; Argentina walkway closed Monday.'),
        W('st1b', 'Afternoon: 1943 and the poets', '#000075', ['portico-ottavia', 'teatro-marcello', 'cosmedin', 'santa-sabina', 'malta-keyhole'],
          "The Ghetto round-up, the theatre with flats on top, the Bocca of Roman Holiday, the oldest Crucifixion, the keyhole.",
          'Any afternoon; Santa Sabina to 19:00.')])]),
]
