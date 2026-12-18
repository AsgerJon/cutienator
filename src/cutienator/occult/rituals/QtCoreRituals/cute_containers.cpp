//  Written by hand on 2026-12-17 (the ledger's P68, P151 and P152): what a
//  cute list, set or map does by Qt's own QMetaSequence and
//  QMetaAssociation, the same rituals for every one of them. 'meta' is what
//  the ritual of the specialization gives, as
//  'ritual_list_meta_sequence_QUrl'; a value is handed over, and written, by
//  the address of one of C++, as Qt's functions take it. Qt's iterators are
//  made and removed in here: no one is left to Python but the one
//  'QMetaContainer::constBegin' gives a walk through a set or a map.
#include <QtCore/qglobal.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>

#include <cstdlib>

//  Puts a copy of a value into a list, in front of what stands at a place.
extern "C" Q_DECL_EXPORT
void ritual_cute_sequence_insert(
    const QMetaSequence *meta,
    void *list,
    long long place,
    const void *value) {
  void *spot = meta->begin(list);
  meta->advanceIterator(spot, place);
  meta->insertValueAtIterator(list, spot, value);
  meta->destroyIterator(spot);
}

//  Takes as many values out of a list as 'count' says, from a place on.
extern "C" Q_DECL_EXPORT
void ritual_cute_sequence_erase(
    const QMetaSequence *meta,
    void *list,
    long long place,
    long long count) {
  void *first = meta->begin(list);
  meta->advanceIterator(first, place);
  void *last = meta->begin(list);
  meta->advanceIterator(last, place + count);
  meta->eraseRangeAtIterator(list, first, last);
  meta->destroyIterator(last);
  meta->destroyIterator(first);
}

//  Writes the key, or the value where 'mapped' says so, an iterator of a set
//  or a map stands at into a place that holds one, as a number or an
//  address, and steps on.
extern "C" Q_DECL_EXPORT
void ritual_cute_association_next(
    const QMetaAssociation *meta,
    void *spot,
    bool mapped,
    void *place) {
  if (mapped) {
    meta->mappedAtConstIterator(spot, place);
  } else {
    meta->keyAtConstIterator(spot, place);
  }
  meta->advanceConstIterator(spot, 1);
}

//  Gives a new copy of the key or the value an iterator stands at, for one
//  of a class of Qt, and steps on. The caller owns it.
extern "C" Q_DECL_EXPORT
void *ritual_cute_association_next_copy(
    const QMetaAssociation *meta,
    void *spot,
    bool mapped) {
  const QMetaType type = mapped ? meta->mappedMetaType()
                                : meta->keyMetaType();
  void *made = type.create();
  if (made != nullptr) {
    ritual_cute_association_next(meta, spot, mapped, made);
  }
  return made;
}

//  Gives the text an iterator stands at, as a key or as a value, and steps
//  on.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_association_next_text(
    const QMetaAssociation *meta,
    void *spot,
    bool mapped) {
  QString *made = new QString();
  ritual_cute_association_next(meta, spot, mapped, made);
  return made;
}

//  Whether the system has room for as many bytes as 'need' says: asks for
//  them and gives them back at once. 'CuteMixin._roomFor' asks it before a
//  function of Qt that asks for room and ends the program where there is
//  none, as 'QString::resize'. Written by hand on 2026-12-18.
extern "C" Q_DECL_EXPORT
bool ritual_cute_room(long long need) {
  if (need < 0)
    return false;
  //  'volatile': a compiler may leave out a 'malloc' freed at once, and
  //  take it to have given memory.
  void *volatile room = std::malloc(size_t(need));
  const bool there = room != nullptr;
  std::free(room);
  return there;
}
