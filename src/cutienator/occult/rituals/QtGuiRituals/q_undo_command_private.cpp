//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qundostack_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(undocommand)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qundostack_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUndoCommandPrivate::QUndoCommandPrivate()
extern "C" Q_DECL_EXPORT
QUndoCommandPrivate *ritual_ZN19QUndoCommandPrivateC1Ev() {
  return new QUndoCommandPrivate();
}

//  QUndoCommandPrivate::~QUndoCommandPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QUndoCommandPrivateD1Ev(QUndoCommandPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(undocommand)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(undocommand)
#include <QtGui/qundostack.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QUndoCommandPrivate::QUndoCommandPrivate(const QUndoCommandPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QUndoCommandPrivate *ritual_ZN19QUndoCommandPrivateC1ERKS_(
    const QUndoCommandPrivate *other) {
  return new QUndoCommandPrivate(*other);
}

//  reads the data member QList<QUndoCommand *>
//      QUndoCommandPrivate::child_list
extern "C" Q_DECL_EXPORT
QList<QUndoCommand *> *ritual_get_19QUndoCommandPrivate10child_list(
    QUndoCommandPrivate *self) {
  return &self->child_list;
}

//  writes the data member QList<QUndoCommand *>
//      QUndoCommandPrivate::child_list
extern "C" Q_DECL_EXPORT
void ritual_set_19QUndoCommandPrivate10child_list(
    QUndoCommandPrivate *self,
    const QList<QUndoCommand *> *value) {
  self->child_list = *value;
}

//  reads the data member QString QUndoCommandPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QUndoCommandPrivate4text(QUndoCommandPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QUndoCommandPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_19QUndoCommandPrivate4text(
    QUndoCommandPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QString QUndoCommandPrivate::actionText
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QUndoCommandPrivate10actionText(
    QUndoCommandPrivate *self) {
  return new QString(self->actionText);
}

//  writes the data member QString QUndoCommandPrivate::actionText
extern "C" Q_DECL_EXPORT
void ritual_set_19QUndoCommandPrivate10actionText(
    QUndoCommandPrivate *self,
    const QString *value) {
  self->actionText = *value;
}

//  reads the data member int QUndoCommandPrivate::id
extern "C" Q_DECL_EXPORT
int ritual_get_19QUndoCommandPrivate2id(QUndoCommandPrivate *self) {
  return self->id;
}

//  writes the data member int QUndoCommandPrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_19QUndoCommandPrivate2id(
    QUndoCommandPrivate *self,
    int value) {
  self->id = value;
}

//  reads the data member bool QUndoCommandPrivate::obsolete
extern "C" Q_DECL_EXPORT
bool ritual_get_19QUndoCommandPrivate8obsolete(QUndoCommandPrivate *self) {
  return self->obsolete;
}

//  writes the data member bool QUndoCommandPrivate::obsolete
extern "C" Q_DECL_EXPORT
void ritual_set_19QUndoCommandPrivate8obsolete(
    QUndoCommandPrivate *self,
    bool value) {
  self->obsolete = value;
}

#endif  // QT_CONFIG(undocommand)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(undocommand)

//  the QMetaType of QUndoCommandPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUndoCommandPrivate() {
  return new QMetaType(QMetaType::fromType<QUndoCommandPrivate>());
}

#endif  // QT_CONFIG(undocommand)
