//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidgetlinecontrol_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidgetlinecontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qchar.h>

//  QWidgetLineControl::MaskInputData::MaskInputData()
extern "C" Q_DECL_EXPORT
QWidgetLineControl::MaskInputData *ritual_ZN18QWidgetLineControl13MaskInputDataC1Ev() {
  return new QWidgetLineControl::MaskInputData();
}

//  reads the data member QChar QWidgetLineControl::MaskInputData::maskChar
extern "C" Q_DECL_EXPORT
QChar *ritual_get_18QWidgetLineControl13MaskInputData8maskChar(
    QWidgetLineControl::MaskInputData *self) {
  return &self->maskChar;
}

//  writes the data member QChar QWidgetLineControl::MaskInputData::maskChar
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl13MaskInputData8maskChar(
    QWidgetLineControl::MaskInputData *self,
    const QChar *value) {
  self->maskChar = *value;
}

//  reads the data member bool QWidgetLineControl::MaskInputData::separator
extern "C" Q_DECL_EXPORT
bool ritual_get_18QWidgetLineControl13MaskInputData9separator(
    QWidgetLineControl::MaskInputData *self) {
  return self->separator;
}

//  writes the data member bool QWidgetLineControl::MaskInputData::separator
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl13MaskInputData9separator(
    QWidgetLineControl::MaskInputData *self,
    bool value) {
  self->separator = value;
}

//  reads the data member Casemode
//      QWidgetLineControl::MaskInputData::caseMode
extern "C" Q_DECL_EXPORT
QWidgetLineControl::MaskInputData::Casemode ritual_get_18QWidgetLineControl13MaskInputData8caseMode(
    QWidgetLineControl::MaskInputData *self) {
  return self->caseMode;
}

//  writes the data member Casemode
//      QWidgetLineControl::MaskInputData::caseMode
extern "C" Q_DECL_EXPORT
void ritual_set_18QWidgetLineControl13MaskInputData8caseMode(
    QWidgetLineControl::MaskInputData *self,
    QWidgetLineControl::MaskInputData::Casemode value) {
  self->caseMode = value;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  QWidgetLineControl::MaskInputData::~MaskInputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWidgetLineControl13MaskInputDataD1Ev(
    QWidgetLineControl::MaskInputData *self) {
  delete self;
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)

//  the QMetaType of QWidgetLineControl::MaskInputData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetLineControl_MaskInputData() {
  return new QMetaType(QMetaType::fromType<QWidgetLineControl::MaskInputData>());
}

#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(lineedit)
