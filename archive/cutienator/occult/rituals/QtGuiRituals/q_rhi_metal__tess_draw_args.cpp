//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiMetal::TessDrawArgs::~TessDrawArgs()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiMetal12TessDrawArgsD1Ev(QRhiMetal::TessDrawArgs *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QRhiMetal::TessDrawArgs::TessDrawArgs()
extern "C" Q_DECL_EXPORT
QRhiMetal::TessDrawArgs *ritual_ZN9QRhiMetal12TessDrawArgsC1Ev() {
  return new QRhiMetal::TessDrawArgs();
}

//  QRhiMetal::TessDrawArgs::TessDrawArgs(const QRhiMetal::TessDrawArgs
//      &other)
extern "C" Q_DECL_EXPORT
QRhiMetal::TessDrawArgs *ritual_ZN9QRhiMetal12TessDrawArgsC1ERKS0_(
    const QRhiMetal::TessDrawArgs *other) {
  return new QRhiMetal::TessDrawArgs(*other);
}

//  reads the data member QMetalCommandBuffer * QRhiMetal::TessDrawArgs::cbD
extern "C" Q_DECL_EXPORT
QMetalCommandBuffer *ritual_get_9QRhiMetal12TessDrawArgs3cbD(
    QRhiMetal::TessDrawArgs *self) {
  return self->cbD;
}

//  writes the data member QMetalCommandBuffer * QRhiMetal::TessDrawArgs::cbD
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiMetal12TessDrawArgs3cbD(
    QRhiMetal::TessDrawArgs *self,
    QMetalCommandBuffer *value) {
  self->cbD = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QRhiMetal::TessDrawArgs, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiMetal_TessDrawArgs() {
  return new QMetaType(QMetaType::fromType<QRhiMetal::TessDrawArgs>());
}

#endif  // QT_CONFIG(metal)
