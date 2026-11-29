//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qkeysequence_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qkeysequence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QKeySequencePrivate::QKeySequencePrivate()
extern "C" Q_DECL_EXPORT
QKeySequencePrivate *ritual_ZN19QKeySequencePrivateC1Ev() {
  return new QKeySequencePrivate();
}

//  QKeySequencePrivate::QKeySequencePrivate(const QKeySequencePrivate &copy)
extern "C" Q_DECL_EXPORT
QKeySequencePrivate *ritual_ZN19QKeySequencePrivateC1ERKS_(
    const QKeySequencePrivate *copy) {
  return new QKeySequencePrivate(*copy);
}

//  QString QKeySequencePrivate::keyName(Qt::Key key,
//      QKeySequence::SequenceFormat format)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QKeySequencePrivate7keyNameEN2Qt3KeyEN12QKeySequence14SequenceFormatE(
    Qt::Key key,
    QKeySequence::SequenceFormat format) {
  return new QString(QKeySequencePrivate::keyName(key, format));
}

//  QKeySequencePrivate::~QKeySequencePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QKeySequencePrivateD1Ev(QKeySequencePrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QKeySequencePrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_19QKeySequencePrivate3ref(QKeySequencePrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QKeySequencePrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_19QKeySequencePrivate3ref(
    QKeySequencePrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)
