//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocument_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextdocument_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTextFragmentData::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextFragmentData10initializeEv(QTextFragmentData *self) {
  self->initialize();
}

//  void QTextFragmentData::invalidate() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QTextFragmentData10invalidateEv(
    const QTextFragmentData *self) {
  self->invalidate();
}

//  void QTextFragmentData::free()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextFragmentData4freeEv(QTextFragmentData *self) {
  self->free();
}

//  QTextFragmentData::~QTextFragmentData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTextFragmentDataD1Ev(QTextFragmentData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextFragmentData::QTextFragmentData()
extern "C" Q_DECL_EXPORT
QTextFragmentData *ritual_ZN17QTextFragmentDataC1Ev() {
  return new QTextFragmentData();
}

//  QTextFragmentData::QTextFragmentData(const QTextFragmentData &other)
extern "C" Q_DECL_EXPORT
QTextFragmentData *ritual_ZN17QTextFragmentDataC1ERKS_(
    const QTextFragmentData *other) {
  return new QTextFragmentData(*other);
}

//  reads the data member int QTextFragmentData::stringPosition
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextFragmentData14stringPosition(QTextFragmentData *self) {
  return self->stringPosition;
}

//  writes the data member int QTextFragmentData::stringPosition
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextFragmentData14stringPosition(
    QTextFragmentData *self,
    int value) {
  self->stringPosition = value;
}

//  reads the data member int QTextFragmentData::format
extern "C" Q_DECL_EXPORT
int ritual_get_17QTextFragmentData6format(QTextFragmentData *self) {
  return self->format;
}

//  writes the data member int QTextFragmentData::format
extern "C" Q_DECL_EXPORT
void ritual_set_17QTextFragmentData6format(
    QTextFragmentData *self,
    int value) {
  self->format = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextFragmentData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFragmentData() {
  return new QMetaType(QMetaType::fromType<QTextFragmentData>());
}
