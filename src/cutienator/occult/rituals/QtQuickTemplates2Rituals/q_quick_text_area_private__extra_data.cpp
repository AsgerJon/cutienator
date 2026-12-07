//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktextarea_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicktextarea_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickTextAreaPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextAreaPrivate9ExtraDataD1Ev(
    QQuickTextAreaPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>

//  QQuickTextAreaPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickTextAreaPrivate::ExtraData *ritual_ZN21QQuickTextAreaPrivate9ExtraDataC1Ev() {
  return new QQuickTextAreaPrivate::ExtraData();
}

//  QQuickTextAreaPrivate::ExtraData::ExtraData(const
//      QQuickTextAreaPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickTextAreaPrivate::ExtraData *ritual_ZN21QQuickTextAreaPrivate9ExtraDataC1ERKS0_(
    const QQuickTextAreaPrivate::ExtraData *other) {
  return new QQuickTextAreaPrivate::ExtraData(*other);
}

//  reads the data member bool QQuickTextAreaPrivate::ExtraData::hasTopInset
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextAreaPrivate9ExtraData11hasTopInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->hasTopInset;
}

//  writes the data member bool QQuickTextAreaPrivate::ExtraData::hasTopInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData11hasTopInset(
    QQuickTextAreaPrivate::ExtraData *self,
    bool value) {
  self->hasTopInset = value;
}

//  reads the data member bool QQuickTextAreaPrivate::ExtraData::hasLeftInset
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextAreaPrivate9ExtraData12hasLeftInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->hasLeftInset;
}

//  writes the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasLeftInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData12hasLeftInset(
    QQuickTextAreaPrivate::ExtraData *self,
    bool value) {
  self->hasLeftInset = value;
}

//  reads the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasRightInset
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextAreaPrivate9ExtraData13hasRightInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->hasRightInset;
}

//  writes the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasRightInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData13hasRightInset(
    QQuickTextAreaPrivate::ExtraData *self,
    bool value) {
  self->hasRightInset = value;
}

//  reads the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasBottomInset
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextAreaPrivate9ExtraData14hasBottomInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->hasBottomInset;
}

//  writes the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasBottomInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData14hasBottomInset(
    QQuickTextAreaPrivate::ExtraData *self,
    bool value) {
  self->hasBottomInset = value;
}

//  reads the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasBackgroundWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextAreaPrivate9ExtraData18hasBackgroundWidth(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->hasBackgroundWidth;
}

//  writes the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasBackgroundWidth
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData18hasBackgroundWidth(
    QQuickTextAreaPrivate::ExtraData *self,
    bool value) {
  self->hasBackgroundWidth = value;
}

//  reads the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasBackgroundHeight
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextAreaPrivate9ExtraData19hasBackgroundHeight(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->hasBackgroundHeight;
}

//  writes the data member bool
//      QQuickTextAreaPrivate::ExtraData::hasBackgroundHeight
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData19hasBackgroundHeight(
    QQuickTextAreaPrivate::ExtraData *self,
    bool value) {
  self->hasBackgroundHeight = value;
}

//  reads the data member qreal QQuickTextAreaPrivate::ExtraData::topInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextAreaPrivate9ExtraData8topInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->topInset;
}

//  writes the data member qreal QQuickTextAreaPrivate::ExtraData::topInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData8topInset(
    QQuickTextAreaPrivate::ExtraData *self,
    qreal value) {
  self->topInset = value;
}

//  reads the data member qreal QQuickTextAreaPrivate::ExtraData::leftInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextAreaPrivate9ExtraData9leftInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->leftInset;
}

//  writes the data member qreal QQuickTextAreaPrivate::ExtraData::leftInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData9leftInset(
    QQuickTextAreaPrivate::ExtraData *self,
    qreal value) {
  self->leftInset = value;
}

//  reads the data member qreal QQuickTextAreaPrivate::ExtraData::rightInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextAreaPrivate9ExtraData10rightInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->rightInset;
}

//  writes the data member qreal QQuickTextAreaPrivate::ExtraData::rightInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData10rightInset(
    QQuickTextAreaPrivate::ExtraData *self,
    qreal value) {
  self->rightInset = value;
}

//  reads the data member qreal QQuickTextAreaPrivate::ExtraData::bottomInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextAreaPrivate9ExtraData11bottomInset(
    QQuickTextAreaPrivate::ExtraData *self) {
  return self->bottomInset;
}

//  writes the data member qreal
//      QQuickTextAreaPrivate::ExtraData::bottomInset
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData11bottomInset(
    QQuickTextAreaPrivate::ExtraData *self,
    qreal value) {
  self->bottomInset = value;
}

//  reads the data member QFont
//      QQuickTextAreaPrivate::ExtraData::requestedFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QQuickTextAreaPrivate9ExtraData13requestedFont(
    QQuickTextAreaPrivate::ExtraData *self) {
  return &self->requestedFont;
}

//  writes the data member QFont
//      QQuickTextAreaPrivate::ExtraData::requestedFont
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextAreaPrivate9ExtraData13requestedFont(
    QQuickTextAreaPrivate::ExtraData *self,
    const QFont *value) {
  self->requestedFont = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextAreaPrivate::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextAreaPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickTextAreaPrivate::ExtraData>());
}
