//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextinput_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextinput_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickTextInputPrivate::MaskInputData::~MaskInputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTextInputPrivate13MaskInputDataD1Ev(
    QQuickTextInputPrivate::MaskInputData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qchar.h>

//  QQuickTextInputPrivate::MaskInputData::MaskInputData()
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::MaskInputData *ritual_ZN22QQuickTextInputPrivate13MaskInputDataC1Ev() {
  return new QQuickTextInputPrivate::MaskInputData();
}

//  QQuickTextInputPrivate::MaskInputData::MaskInputData(const
//      QQuickTextInputPrivate::MaskInputData &other)
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::MaskInputData *ritual_ZN22QQuickTextInputPrivate13MaskInputDataC1ERKS0_(
    const QQuickTextInputPrivate::MaskInputData *other) {
  return new QQuickTextInputPrivate::MaskInputData(*other);
}

//  reads the data member QChar
//      QQuickTextInputPrivate::MaskInputData::maskChar
extern "C" Q_DECL_EXPORT
QChar *ritual_get_22QQuickTextInputPrivate13MaskInputData8maskChar(
    QQuickTextInputPrivate::MaskInputData *self) {
  return &self->maskChar;
}

//  writes the data member QChar
//      QQuickTextInputPrivate::MaskInputData::maskChar
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate13MaskInputData8maskChar(
    QQuickTextInputPrivate::MaskInputData *self,
    const QChar *value) {
  self->maskChar = *value;
}

//  reads the data member bool
//      QQuickTextInputPrivate::MaskInputData::separator
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextInputPrivate13MaskInputData9separator(
    QQuickTextInputPrivate::MaskInputData *self) {
  return self->separator;
}

//  writes the data member bool
//      QQuickTextInputPrivate::MaskInputData::separator
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate13MaskInputData9separator(
    QQuickTextInputPrivate::MaskInputData *self,
    bool value) {
  self->separator = value;
}

//  reads the data member Casemode
//      QQuickTextInputPrivate::MaskInputData::caseMode
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::MaskInputData::Casemode ritual_get_22QQuickTextInputPrivate13MaskInputData8caseMode(
    QQuickTextInputPrivate::MaskInputData *self) {
  return self->caseMode;
}

//  writes the data member Casemode
//      QQuickTextInputPrivate::MaskInputData::caseMode
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate13MaskInputData8caseMode(
    QQuickTextInputPrivate::MaskInputData *self,
    QQuickTextInputPrivate::MaskInputData::Casemode value) {
  self->caseMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextInputPrivate::MaskInputData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextInputPrivate_MaskInputData() {
  return new QMetaType(QMetaType::fromType<QQuickTextInputPrivate::MaskInputData>());
}
