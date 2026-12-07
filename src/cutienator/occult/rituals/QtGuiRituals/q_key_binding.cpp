//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qkeysequence_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qkeysequence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QKeyBinding::~QKeyBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QKeyBindingD1Ev(QKeyBinding *self) {
  delete self;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtCore/qnamespace.h>

//  QKeyBinding::QKeyBinding()
extern "C" Q_DECL_EXPORT
QKeyBinding *ritual_ZN11QKeyBindingC1Ev() {
  return new QKeyBinding();
}

//  QKeyBinding::QKeyBinding(const QKeyBinding &other)
extern "C" Q_DECL_EXPORT
QKeyBinding *ritual_ZN11QKeyBindingC1ERKS_(const QKeyBinding *other) {
  return new QKeyBinding(*other);
}

//  reads the data member QKeySequence::StandardKey QKeyBinding::standardKey
extern "C" Q_DECL_EXPORT
QKeySequence::StandardKey ritual_get_11QKeyBinding11standardKey(
    QKeyBinding *self) {
  return self->standardKey;
}

//  writes the data member QKeySequence::StandardKey QKeyBinding::standardKey
extern "C" Q_DECL_EXPORT
void ritual_set_11QKeyBinding11standardKey(
    QKeyBinding *self,
    QKeySequence::StandardKey value) {
  self->standardKey = value;
}

//  reads the data member uchar QKeyBinding::priority
extern "C" Q_DECL_EXPORT
uchar ritual_get_11QKeyBinding8priority(QKeyBinding *self) {
  return self->priority;
}

//  writes the data member uchar QKeyBinding::priority
extern "C" Q_DECL_EXPORT
void ritual_set_11QKeyBinding8priority(QKeyBinding *self, uchar value) {
  self->priority = value;
}

//  reads the data member QKeyCombination QKeyBinding::shortcut
extern "C" Q_DECL_EXPORT
QKeyCombination *ritual_get_11QKeyBinding8shortcut(QKeyBinding *self) {
  return &self->shortcut;
}

//  writes the data member QKeyCombination QKeyBinding::shortcut
extern "C" Q_DECL_EXPORT
void ritual_set_11QKeyBinding8shortcut(
    QKeyBinding *self,
    const QKeyCombination *value) {
  self->shortcut = *value;
}

//  reads the data member uint QKeyBinding::platform
extern "C" Q_DECL_EXPORT
uint ritual_get_11QKeyBinding8platform(QKeyBinding *self) {
  return self->platform;
}

//  writes the data member uint QKeyBinding::platform
extern "C" Q_DECL_EXPORT
void ritual_set_11QKeyBinding8platform(QKeyBinding *self, uint value) {
  self->platform = value;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)

//  the QMetaType of QKeyBinding, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QKeyBinding() {
  return new QMetaType(QMetaType::fromType<QKeyBinding>());
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)
