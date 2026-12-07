//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qdrawutil.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qdrawutil.h>

//  QTileRules::QTileRules(Qt::TileRule horizontalRule, Qt::TileRule
//      verticalRule)
extern "C" Q_DECL_EXPORT
QTileRules *ritual_ZN10QTileRulesC1EN2Qt8TileRuleES1_(
    Qt::TileRule horizontalRule,
    Qt::TileRule verticalRule) {
  return new QTileRules(horizontalRule, verticalRule);
}

//  QTileRules::QTileRules(Qt::TileRule rule)
extern "C" Q_DECL_EXPORT
QTileRules *ritual_ZN10QTileRulesC1EN2Qt8TileRuleE(Qt::TileRule rule) {
  return new QTileRules(rule);
}

//  QTileRules::~QTileRules()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTileRulesD1Ev(QTileRules *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTileRules::QTileRules(const QTileRules &other)
extern "C" Q_DECL_EXPORT
QTileRules *ritual_ZN10QTileRulesC1ERKS_(const QTileRules *other) {
  return new QTileRules(*other);
}

//  reads the data member Qt::TileRule QTileRules::horizontal
extern "C" Q_DECL_EXPORT
Qt::TileRule ritual_get_10QTileRules10horizontal(QTileRules *self) {
  return self->horizontal;
}

//  writes the data member Qt::TileRule QTileRules::horizontal
extern "C" Q_DECL_EXPORT
void ritual_set_10QTileRules10horizontal(
    QTileRules *self,
    Qt::TileRule value) {
  self->horizontal = value;
}

//  reads the data member Qt::TileRule QTileRules::vertical
extern "C" Q_DECL_EXPORT
Qt::TileRule ritual_get_10QTileRules8vertical(QTileRules *self) {
  return self->vertical;
}

//  writes the data member Qt::TileRule QTileRules::vertical
extern "C" Q_DECL_EXPORT
void ritual_set_10QTileRules8vertical(QTileRules *self, Qt::TileRule value) {
  self->vertical = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTileRules, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTileRules() {
  return new QMetaType(QMetaType::fromType<QTileRules>());
}
