//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhimetal_p.h>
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
