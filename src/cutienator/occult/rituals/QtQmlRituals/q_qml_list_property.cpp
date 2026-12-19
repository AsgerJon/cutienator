//  Written by hand on 2026-12-07, whole, from QtQml/qqmllist.h, Qt 6.12.0,
//  for the cute QQmlListProperty written by hand the same day. No class
//  run writes this file; see bin/dev_tooling/by_hand.txt.
//  Qt's QQmlListProperty<T> is one struct for every T: the object, a data
//  pointer and six function pointers, 'append', 'count', 'at', 'clear',
//  'replace' and 'removeLast', each taking the struct itself. Every ritual
//  here takes it as a QQmlListProperty<QObject>, as Qt's own QML engine
//  reads every QQmlListProperty<T> (qtdeclarative/src/qml/jsruntime/
//  qv4engine.cpp, 'static_cast<const QQmlListProperty<QObject> *>(ptr)',
//  and qtdeclarative/src/qml/qml/qqmlmetatype_p.h): the struct is laid out
//  alike for every T, and every T Qt lists so is built on QObject first,
//  so a 'T *' is the 'QObject *' at the same address. The rituals of the
//  classes giving such a struct make the copy, as 'new
//  QQmlListProperty<T>', and their drop rituals remove it; none is made or
//  removed here. Python asks 'ritual_cute_qml_list_property_offers' before
//  it calls a function pointer, and refuses the call where it is null; the
//  rituals check once more, so that no null function pointer is ever run.
#include <QtQml/qqmllist.h>
#include <QtCore/qobject.h>

//  Written by hand on 2026-12-07: 'object', the QObject the list belongs
//  to, as Qt's struct holds it.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_qml_list_property_object(
    QQmlListProperty<QObject> *self) {
  return self->object;
}

//  Written by hand on 2026-12-07: which of the six function pointers the
//  struct holds, one bit each, so that Python refuses what it lacks:
//  1 'append', 2 'count', 4 'at', 8 'clear', 16 'replace', 32
//  'removeLast'.
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_qml_list_property_offers(
    QQmlListProperty<QObject> *self) {
  unsigned int offers = 0u;
  if (self->append) {
    offers |= 1u;
  }
  if (self->count) {
    offers |= 2u;
  }
  if (self->at) {
    offers |= 4u;
  }
  if (self->clear) {
    offers |= 8u;
  }
  if (self->replace) {
    offers |= 16u;
  }
  if (self->removeLast) {
    offers |= 32u;
  }
  return offers;
}

//  Written by hand on 2026-12-07: calls 'count', as QML does to read the
//  length of the list. Gives -1 where the struct holds no 'count'.
extern "C" Q_DECL_EXPORT
long long ritual_cute_qml_list_property_count(
    QQmlListProperty<QObject> *self) {
  if (!self->count) {
    return -1;
  }
  return static_cast<long long>(self->count(self));
}

//  Written by hand on 2026-12-07: calls 'at', which gives the object at a
//  place. Python checks the place against 'count' first: Qt's own 'at'
//  functions do not. Gives null where the struct holds no 'at'.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_qml_list_property_at(
    QQmlListProperty<QObject> *self,
    long long index) {
  if (!self->at) {
    return nullptr;
  }
  return self->at(self, static_cast<qsizetype>(index));
}

//  Written by hand on 2026-12-07: calls 'append' with an object, or with
//  null. Gives false, calling nothing, where the struct holds no 'append'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_list_property_append(
    QQmlListProperty<QObject> *self,
    QObject *object) {
  if (!self->append) {
    return false;
  }
  self->append(self, object);
  return true;
}

//  Written by hand on 2026-12-07: calls 'clear'. Gives false, calling
//  nothing, where the struct holds no 'clear'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_list_property_clear(
    QQmlListProperty<QObject> *self) {
  if (!self->clear) {
    return false;
  }
  self->clear(self);
  return true;
}

//  Written by hand on 2026-12-07: calls 'replace' with a place and an
//  object, or null. Python checks the place against 'count' first. Gives
//  false, calling nothing, where the struct holds no 'replace'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_list_property_replace(
    QQmlListProperty<QObject> *self,
    long long index,
    QObject *object) {
  if (!self->replace) {
    return false;
  }
  self->replace(self, static_cast<qsizetype>(index), object);
  return true;
}

//  Written by hand on 2026-12-07: calls 'removeLast'. Python checks first
//  that the list holds an object: Qt's own functions do not. Gives false,
//  calling nothing, where the struct holds no 'removeLast'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_list_property_remove_last(
    QQmlListProperty<QObject> *self) {
  if (!self->removeLast) {
    return false;
  }
  self->removeLast(self);
  return true;
}

//  Written by hand on 2026-12-07: Qt's 'bool QQmlListProperty<T>::
//  operator==(const QQmlListProperty &o) const', true where the object,
//  the data pointer and all six function pointers are the same.
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_list_property_equals(
    QQmlListProperty<QObject> *self,
    const QQmlListProperty<QObject> *other) {
  return *self == *other;
}

//  Written by hand on 2026-12-19 (the ledger's P130): a copy of the struct
//  a QVariant holds, as the value of 'property list<Page> many' of QML
//  reads, which Python owns and removes by the ritual below.
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_cute_qml_list_property_copy(
    const QQmlListProperty<QObject> *held) {
  return new QQmlListProperty<QObject>(*held);
}

//  Written by hand on 2026-12-19: removes a copy the ritual above made.
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_list_property_drop(QQmlListProperty<QObject> *self) {
  delete self;
}
