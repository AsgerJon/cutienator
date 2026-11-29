//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qunicodetools_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qunicodetools_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUnicodeTools::ScriptItem::~ScriptItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QUnicodeTools10ScriptItemD1Ev(
    QUnicodeTools::ScriptItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUnicodeTools::ScriptItem::ScriptItem()
extern "C" Q_DECL_EXPORT
QUnicodeTools::ScriptItem *ritual_ZN13QUnicodeTools10ScriptItemC1Ev() {
  return new QUnicodeTools::ScriptItem();
}

//  QUnicodeTools::ScriptItem::ScriptItem(const QUnicodeTools::ScriptItem
//      &other)
extern "C" Q_DECL_EXPORT
QUnicodeTools::ScriptItem *ritual_ZN13QUnicodeTools10ScriptItemC1ERKS0_(
    const QUnicodeTools::ScriptItem *other) {
  return new QUnicodeTools::ScriptItem(*other);
}

//  reads the data member qsizetype QUnicodeTools::ScriptItem::position
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QUnicodeTools10ScriptItem8position(
    QUnicodeTools::ScriptItem *self) {
  return self->position;
}

//  writes the data member qsizetype QUnicodeTools::ScriptItem::position
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnicodeTools10ScriptItem8position(
    QUnicodeTools::ScriptItem *self,
    qsizetype value) {
  self->position = value;
}

//  reads the data member QChar::Script QUnicodeTools::ScriptItem::script
extern "C" Q_DECL_EXPORT
QChar::Script ritual_get_13QUnicodeTools10ScriptItem6script(
    QUnicodeTools::ScriptItem *self) {
  return self->script;
}

//  writes the data member QChar::Script QUnicodeTools::ScriptItem::script
extern "C" Q_DECL_EXPORT
void ritual_set_13QUnicodeTools10ScriptItem6script(
    QUnicodeTools::ScriptItem *self,
    QChar::Script value) {
  self->script = value;
}
