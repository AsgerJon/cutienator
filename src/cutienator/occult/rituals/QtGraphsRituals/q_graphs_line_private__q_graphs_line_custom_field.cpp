//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qgraphstheme_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qgraphstheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGraphsLinePrivate::QGraphsLineCustomField::QGraphsLineCustomField()
extern "C" Q_DECL_EXPORT
QGraphsLinePrivate::QGraphsLineCustomField *ritual_ZN18QGraphsLinePrivate22QGraphsLineCustomFieldC1Ev() {
  return new QGraphsLinePrivate::QGraphsLineCustomField();
}

//  QGraphsLinePrivate::QGraphsLineCustomField::~QGraphsLineCustomField()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGraphsLinePrivate22QGraphsLineCustomFieldD1Ev(
    QGraphsLinePrivate::QGraphsLineCustomField *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGraphsLinePrivate::QGraphsLineCustomField::QGraphsLineCustomField(const
//      QGraphsLinePrivate::QGraphsLineCustomField &other)
extern "C" Q_DECL_EXPORT
QGraphsLinePrivate::QGraphsLineCustomField *ritual_ZN18QGraphsLinePrivate22QGraphsLineCustomFieldC1ERKS0_(
    const QGraphsLinePrivate::QGraphsLineCustomField *other) {
  return new QGraphsLinePrivate::QGraphsLineCustomField(*other);
}

//  reads the data member bool
//      QGraphsLinePrivate::QGraphsLineCustomField::mainColorCustom
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGraphsLinePrivate22QGraphsLineCustomField15mainColorCustom(
    QGraphsLinePrivate::QGraphsLineCustomField *self) {
  return self->mainColorCustom;
}

//  writes the data member bool
//      QGraphsLinePrivate::QGraphsLineCustomField::mainColorCustom
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate22QGraphsLineCustomField15mainColorCustom(
    QGraphsLinePrivate::QGraphsLineCustomField *self,
    bool value) {
  self->mainColorCustom = value;
}

//  reads the data member bool
//      QGraphsLinePrivate::QGraphsLineCustomField::subColorCustom
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGraphsLinePrivate22QGraphsLineCustomField14subColorCustom(
    QGraphsLinePrivate::QGraphsLineCustomField *self) {
  return self->subColorCustom;
}

//  writes the data member bool
//      QGraphsLinePrivate::QGraphsLineCustomField::subColorCustom
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate22QGraphsLineCustomField14subColorCustom(
    QGraphsLinePrivate::QGraphsLineCustomField *self,
    bool value) {
  self->subColorCustom = value;
}

//  reads the data member bool
//      QGraphsLinePrivate::QGraphsLineCustomField::labelTextColorCustom
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGraphsLinePrivate22QGraphsLineCustomField20labelTextColorCustom(
    QGraphsLinePrivate::QGraphsLineCustomField *self) {
  return self->labelTextColorCustom;
}

//  writes the data member bool
//      QGraphsLinePrivate::QGraphsLineCustomField::labelTextColorCustom
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate22QGraphsLineCustomField20labelTextColorCustom(
    QGraphsLinePrivate::QGraphsLineCustomField *self,
    bool value) {
  self->labelTextColorCustom = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGraphsLinePrivate::QGraphsLineCustomField, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphsLinePrivate_QGraphsLineCustomField() {
  return new QMetaType(QMetaType::fromType<QGraphsLinePrivate::QGraphsLineCustomField>());
}
