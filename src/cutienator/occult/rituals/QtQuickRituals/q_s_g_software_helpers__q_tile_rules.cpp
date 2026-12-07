//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgsoftwareinternalimagenode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgsoftwareinternalimagenode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGSoftwareHelpers::QTileRules::QTileRules(Qt::TileRule horizontalRule,
//      Qt::TileRule verticalRule)
extern "C" Q_DECL_EXPORT
QSGSoftwareHelpers::QTileRules *ritual_ZN18QSGSoftwareHelpers10QTileRulesC1EN2Qt8TileRuleES2_(
    Qt::TileRule horizontalRule,
    Qt::TileRule verticalRule) {
  return new QSGSoftwareHelpers::QTileRules(horizontalRule, verticalRule);
}

//  QSGSoftwareHelpers::QTileRules::QTileRules(Qt::TileRule rule)
extern "C" Q_DECL_EXPORT
QSGSoftwareHelpers::QTileRules *ritual_ZN18QSGSoftwareHelpers10QTileRulesC1EN2Qt8TileRuleE(
    Qt::TileRule rule) {
  return new QSGSoftwareHelpers::QTileRules(rule);
}

//  QSGSoftwareHelpers::QTileRules::~QTileRules()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGSoftwareHelpers10QTileRulesD1Ev(
    QSGSoftwareHelpers::QTileRules *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGSoftwareHelpers::QTileRules::QTileRules(const
//      QSGSoftwareHelpers::QTileRules &other)
extern "C" Q_DECL_EXPORT
QSGSoftwareHelpers::QTileRules *ritual_ZN18QSGSoftwareHelpers10QTileRulesC1ERKS0_(
    const QSGSoftwareHelpers::QTileRules *other) {
  return new QSGSoftwareHelpers::QTileRules(*other);
}

//  reads the data member Qt::TileRule
//      QSGSoftwareHelpers::QTileRules::horizontal
extern "C" Q_DECL_EXPORT
Qt::TileRule ritual_get_18QSGSoftwareHelpers10QTileRules10horizontal(
    QSGSoftwareHelpers::QTileRules *self) {
  return self->horizontal;
}

//  writes the data member Qt::TileRule
//      QSGSoftwareHelpers::QTileRules::horizontal
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGSoftwareHelpers10QTileRules10horizontal(
    QSGSoftwareHelpers::QTileRules *self,
    Qt::TileRule value) {
  self->horizontal = value;
}

//  reads the data member Qt::TileRule
//      QSGSoftwareHelpers::QTileRules::vertical
extern "C" Q_DECL_EXPORT
Qt::TileRule ritual_get_18QSGSoftwareHelpers10QTileRules8vertical(
    QSGSoftwareHelpers::QTileRules *self) {
  return self->vertical;
}

//  writes the data member Qt::TileRule
//      QSGSoftwareHelpers::QTileRules::vertical
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGSoftwareHelpers10QTileRules8vertical(
    QSGSoftwareHelpers::QTileRules *self,
    Qt::TileRule value) {
  self->vertical = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGSoftwareHelpers::QTileRules, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGSoftwareHelpers_QTileRules() {
  return new QMetaType(QMetaType::fromType<QSGSoftwareHelpers::QTileRules>());
}
