//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4string_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4string_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  void QV4::Heap::StringOrSymbol::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap14StringOrSymbol4initEv(
    QV4::Heap::StringOrSymbol *self) {
  self->init();
}

//  QStringPrivate &QV4::Heap::StringOrSymbol::text() const
extern "C" Q_DECL_EXPORT
QStringPrivate *ritual_ZNK3QV44Heap14StringOrSymbol4textEv(
    const QV4::Heap::StringOrSymbol *self) {
  return &(self->text());
}

//  QString QV4::Heap::StringOrSymbol::toQString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK3QV44Heap14StringOrSymbol9toQStringEv(
    const QV4::Heap::StringOrSymbol *self) {
  return new QString(self->toQString());
}

//  unsigned int QV4::Heap::StringOrSymbol::hashValue() const
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZNK3QV44Heap14StringOrSymbol9hashValueEv(
    const QV4::Heap::StringOrSymbol *self) {
  return self->hashValue();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/6.12.0/QtQml/private/qv4propertykey_p.h>

//  reads the data member PropertyKey QV4::Heap::StringOrSymbol::identifier
extern "C" Q_DECL_EXPORT
QV4::PropertyKey *ritual_get_3QV44Heap14StringOrSymbol10identifier(
    QV4::Heap::StringOrSymbol *self) {
  return &self->identifier;
}

//  writes the data member PropertyKey QV4::Heap::StringOrSymbol::identifier
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14StringOrSymbol10identifier(
    QV4::Heap::StringOrSymbol *self,
    const QV4::PropertyKey *value) {
  self->identifier = *value;
}

//  reads the data member uint QV4::Heap::StringOrSymbol::subtype
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap14StringOrSymbol7subtype(
    QV4::Heap::StringOrSymbol *self) {
  return self->subtype;
}

//  writes the data member uint QV4::Heap::StringOrSymbol::subtype
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14StringOrSymbol7subtype(
    QV4::Heap::StringOrSymbol *self,
    uint value) {
  self->subtype = value;
}

//  reads the data member uint QV4::Heap::StringOrSymbol::stringHash
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap14StringOrSymbol10stringHash(
    QV4::Heap::StringOrSymbol *self) {
  return self->stringHash;
}

//  writes the data member uint QV4::Heap::StringOrSymbol::stringHash
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap14StringOrSymbol10stringHash(
    QV4::Heap::StringOrSymbol *self,
    uint value) {
  self->stringHash = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  void QV4::Heap::StringOrSymbol::markObjects(Heap::Base *that, MarkStack
//      *markStack)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap14StringOrSymbol11markObjectsEPNS0_4BaseEPNS_9MarkStackE(
    QV4::Heap::Base *that,
    QV4::MarkStack *markStack) {
  QV4::Heap::StringOrSymbol::markObjects(that, markStack);
}

//  void QV4::Heap::StringOrSymbol::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap14StringOrSymbol7destroyEv(
    QV4::Heap::StringOrSymbol *self) {
  self->destroy();
}

//  void QV4::Heap::StringOrSymbol::createHashValue() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV44Heap14StringOrSymbol15createHashValueEv(
    const QV4::Heap::StringOrSymbol *self) {
  self->createHashValue();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QV4::Heap::StringOrSymbol::init(QStringPrivate text)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap14StringOrSymbol4initE17QArrayDataPointerIDsE(
    QV4::Heap::StringOrSymbol *self,
    const QStringPrivate *text) {
  self->init(*text);
}
