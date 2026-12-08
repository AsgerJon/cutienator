//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktextfield_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicktextfield_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickTextFieldPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTextFieldPrivate9ExtraDataD1Ev(
    QQuickTextFieldPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>

//  QQuickTextFieldPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickTextFieldPrivate::ExtraData *ritual_ZN22QQuickTextFieldPrivate9ExtraDataC1Ev() {
  return new QQuickTextFieldPrivate::ExtraData();
}

//  QQuickTextFieldPrivate::ExtraData::ExtraData(const
//      QQuickTextFieldPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickTextFieldPrivate::ExtraData *ritual_ZN22QQuickTextFieldPrivate9ExtraDataC1ERKS0_(
    const QQuickTextFieldPrivate::ExtraData *other) {
  return new QQuickTextFieldPrivate::ExtraData(*other);
}

//  reads the data member bool QQuickTextFieldPrivate::ExtraData::hasTopInset
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextFieldPrivate9ExtraData11hasTopInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->hasTopInset;
}

//  writes the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasTopInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData11hasTopInset(
    QQuickTextFieldPrivate::ExtraData *self,
    bool value) {
  self->hasTopInset = value;
}

//  reads the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasLeftInset
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextFieldPrivate9ExtraData12hasLeftInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->hasLeftInset;
}

//  writes the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasLeftInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData12hasLeftInset(
    QQuickTextFieldPrivate::ExtraData *self,
    bool value) {
  self->hasLeftInset = value;
}

//  reads the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasRightInset
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextFieldPrivate9ExtraData13hasRightInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->hasRightInset;
}

//  writes the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasRightInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData13hasRightInset(
    QQuickTextFieldPrivate::ExtraData *self,
    bool value) {
  self->hasRightInset = value;
}

//  reads the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasBottomInset
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextFieldPrivate9ExtraData14hasBottomInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->hasBottomInset;
}

//  writes the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasBottomInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData14hasBottomInset(
    QQuickTextFieldPrivate::ExtraData *self,
    bool value) {
  self->hasBottomInset = value;
}

//  reads the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasBackgroundWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextFieldPrivate9ExtraData18hasBackgroundWidth(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->hasBackgroundWidth;
}

//  writes the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasBackgroundWidth
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData18hasBackgroundWidth(
    QQuickTextFieldPrivate::ExtraData *self,
    bool value) {
  self->hasBackgroundWidth = value;
}

//  reads the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasBackgroundHeight
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTextFieldPrivate9ExtraData19hasBackgroundHeight(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->hasBackgroundHeight;
}

//  writes the data member bool
//      QQuickTextFieldPrivate::ExtraData::hasBackgroundHeight
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData19hasBackgroundHeight(
    QQuickTextFieldPrivate::ExtraData *self,
    bool value) {
  self->hasBackgroundHeight = value;
}

//  reads the data member qreal QQuickTextFieldPrivate::ExtraData::topInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextFieldPrivate9ExtraData8topInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->topInset;
}

//  writes the data member qreal QQuickTextFieldPrivate::ExtraData::topInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData8topInset(
    QQuickTextFieldPrivate::ExtraData *self,
    qreal value) {
  self->topInset = value;
}

//  reads the data member qreal QQuickTextFieldPrivate::ExtraData::leftInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextFieldPrivate9ExtraData9leftInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->leftInset;
}

//  writes the data member qreal QQuickTextFieldPrivate::ExtraData::leftInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData9leftInset(
    QQuickTextFieldPrivate::ExtraData *self,
    qreal value) {
  self->leftInset = value;
}

//  reads the data member qreal QQuickTextFieldPrivate::ExtraData::rightInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextFieldPrivate9ExtraData10rightInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->rightInset;
}

//  writes the data member qreal
//      QQuickTextFieldPrivate::ExtraData::rightInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData10rightInset(
    QQuickTextFieldPrivate::ExtraData *self,
    qreal value) {
  self->rightInset = value;
}

//  reads the data member qreal
//      QQuickTextFieldPrivate::ExtraData::bottomInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTextFieldPrivate9ExtraData11bottomInset(
    QQuickTextFieldPrivate::ExtraData *self) {
  return self->bottomInset;
}

//  writes the data member qreal
//      QQuickTextFieldPrivate::ExtraData::bottomInset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData11bottomInset(
    QQuickTextFieldPrivate::ExtraData *self,
    qreal value) {
  self->bottomInset = value;
}

//  reads the data member QFont
//      QQuickTextFieldPrivate::ExtraData::requestedFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_22QQuickTextFieldPrivate9ExtraData13requestedFont(
    QQuickTextFieldPrivate::ExtraData *self) {
  return &self->requestedFont;
}

//  writes the data member QFont
//      QQuickTextFieldPrivate::ExtraData::requestedFont
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextFieldPrivate9ExtraData13requestedFont(
    QQuickTextFieldPrivate::ExtraData *self,
    const QFont *value) {
  self->requestedFont = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextFieldPrivate::ExtraData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextFieldPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickTextFieldPrivate::ExtraData>());
}
