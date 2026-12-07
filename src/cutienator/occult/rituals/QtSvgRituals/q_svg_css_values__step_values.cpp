//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgcssvalues_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtSvg/qtsvgglobal.h>
#include <QtSvg/private/qtsvgglobal_p.h>
#if QT_CONFIG(cssparser)
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgcssvalues_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgCssValues::StepValues::~StepValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgCssValues10StepValuesD1Ev(
    QSvgCssValues::StepValues *self) {
  delete self;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)

//  QSvgCssValues::StepValues::StepValues()
extern "C" Q_DECL_EXPORT
QSvgCssValues::StepValues *ritual_ZN13QSvgCssValues10StepValuesC1Ev() {
  return new QSvgCssValues::StepValues();
}

//  QSvgCssValues::StepValues::StepValues(const QSvgCssValues::StepValues
//      &other)
extern "C" Q_DECL_EXPORT
QSvgCssValues::StepValues *ritual_ZN13QSvgCssValues10StepValuesC1ERKS0_(
    const QSvgCssValues::StepValues *other) {
  return new QSvgCssValues::StepValues(*other);
}

//  reads the data member quint32 QSvgCssValues::StepValues::steps
extern "C" Q_DECL_EXPORT
quint32 ritual_get_13QSvgCssValues10StepValues5steps(
    QSvgCssValues::StepValues *self) {
  return self->steps;
}

//  writes the data member quint32 QSvgCssValues::StepValues::steps
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgCssValues10StepValues5steps(
    QSvgCssValues::StepValues *self,
    quint32 value) {
  self->steps = value;
}

//  reads the data member StepPosition
//      QSvgCssValues::StepValues::stepPosition
extern "C" Q_DECL_EXPORT
QSvgCssValues::StepPosition ritual_get_13QSvgCssValues10StepValues12stepPosition(
    QSvgCssValues::StepValues *self) {
  return self->stepPosition;
}

//  writes the data member StepPosition
//      QSvgCssValues::StepValues::stepPosition
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgCssValues10StepValues12stepPosition(
    QSvgCssValues::StepValues *self,
    QSvgCssValues::StepPosition value) {
  self->stepPosition = value;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)

//  the QMetaType of QSvgCssValues::StepValues, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgCssValues_StepValues() {
  return new QMetaType(QMetaType::fromType<QSvgCssValues::StepValues>());
}

#endif  // QT_CONFIG(cssparser)
