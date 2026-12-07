//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qcompleter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(completer)
#if QT_CONFIG(completer)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(completer)
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qcompleter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QCompletionModel *QCompletionModelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCompletionModel *ritual_ZN23QCompletionModelPrivate6q_funcEv(
    QCompletionModelPrivate *self) {
  return self->q_func();
}

//  const QCompletionModel *QCompletionModelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCompletionModel *ritual_ZNK23QCompletionModelPrivate6q_funcEv(
    const QCompletionModelPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(completer)
#if QT_CONFIG(completer)

//  QCompletionModelPrivate::QCompletionModelPrivate()
extern "C" Q_DECL_EXPORT
QCompletionModelPrivate *ritual_ZN23QCompletionModelPrivateC1Ev() {
  return new QCompletionModelPrivate();
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(completer)
#if QT_CONFIG(completer)

//  the QMetaType of QCompletionModelPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCompletionModelPrivate() {
  return new QMetaType(QMetaType::fromType<QCompletionModelPrivate>());
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)
