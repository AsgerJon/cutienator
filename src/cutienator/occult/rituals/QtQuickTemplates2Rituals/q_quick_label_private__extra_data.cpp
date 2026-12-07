//  Edited by hand on 2026-11-25: the header 'qquicklabel_p.h' is
//  included before 'qquicklabel_p_p.h', which uses 'QQuickLabel' and
//  does not include it. Kept as it is when the generator runs again.
//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicklabel_p_p.h,
//  Qt 6.12.0.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicklabel_p.h>
#include <QtQuickTemplates2/private/qquicklabel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>

//  QQuickLabelPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickLabelPrivate::ExtraData *ritual_ZN18QQuickLabelPrivate9ExtraDataC1Ev() {
  return new QQuickLabelPrivate::ExtraData();
}

//  reads the data member bool QQuickLabelPrivate::ExtraData::hasTopInset
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickLabelPrivate9ExtraData11hasTopInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->hasTopInset;
}

//  writes the data member bool QQuickLabelPrivate::ExtraData::hasTopInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData11hasTopInset(
    QQuickLabelPrivate::ExtraData *self,
    bool value) {
  self->hasTopInset = value;
}

//  reads the data member bool QQuickLabelPrivate::ExtraData::hasLeftInset
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickLabelPrivate9ExtraData12hasLeftInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->hasLeftInset;
}

//  writes the data member bool QQuickLabelPrivate::ExtraData::hasLeftInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData12hasLeftInset(
    QQuickLabelPrivate::ExtraData *self,
    bool value) {
  self->hasLeftInset = value;
}

//  reads the data member bool QQuickLabelPrivate::ExtraData::hasRightInset
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickLabelPrivate9ExtraData13hasRightInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->hasRightInset;
}

//  writes the data member bool QQuickLabelPrivate::ExtraData::hasRightInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData13hasRightInset(
    QQuickLabelPrivate::ExtraData *self,
    bool value) {
  self->hasRightInset = value;
}

//  reads the data member bool QQuickLabelPrivate::ExtraData::hasBottomInset
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickLabelPrivate9ExtraData14hasBottomInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->hasBottomInset;
}

//  writes the data member bool QQuickLabelPrivate::ExtraData::hasBottomInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData14hasBottomInset(
    QQuickLabelPrivate::ExtraData *self,
    bool value) {
  self->hasBottomInset = value;
}

//  reads the data member bool
//      QQuickLabelPrivate::ExtraData::hasBackgroundWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickLabelPrivate9ExtraData18hasBackgroundWidth(
    QQuickLabelPrivate::ExtraData *self) {
  return self->hasBackgroundWidth;
}

//  writes the data member bool
//      QQuickLabelPrivate::ExtraData::hasBackgroundWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData18hasBackgroundWidth(
    QQuickLabelPrivate::ExtraData *self,
    bool value) {
  self->hasBackgroundWidth = value;
}

//  reads the data member bool
//      QQuickLabelPrivate::ExtraData::hasBackgroundHeight
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickLabelPrivate9ExtraData19hasBackgroundHeight(
    QQuickLabelPrivate::ExtraData *self) {
  return self->hasBackgroundHeight;
}

//  writes the data member bool
//      QQuickLabelPrivate::ExtraData::hasBackgroundHeight
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData19hasBackgroundHeight(
    QQuickLabelPrivate::ExtraData *self,
    bool value) {
  self->hasBackgroundHeight = value;
}

//  reads the data member qreal QQuickLabelPrivate::ExtraData::topInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickLabelPrivate9ExtraData8topInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->topInset;
}

//  writes the data member qreal QQuickLabelPrivate::ExtraData::topInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData8topInset(
    QQuickLabelPrivate::ExtraData *self,
    qreal value) {
  self->topInset = value;
}

//  reads the data member qreal QQuickLabelPrivate::ExtraData::leftInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickLabelPrivate9ExtraData9leftInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->leftInset;
}

//  writes the data member qreal QQuickLabelPrivate::ExtraData::leftInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData9leftInset(
    QQuickLabelPrivate::ExtraData *self,
    qreal value) {
  self->leftInset = value;
}

//  reads the data member qreal QQuickLabelPrivate::ExtraData::rightInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickLabelPrivate9ExtraData10rightInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->rightInset;
}

//  writes the data member qreal QQuickLabelPrivate::ExtraData::rightInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData10rightInset(
    QQuickLabelPrivate::ExtraData *self,
    qreal value) {
  self->rightInset = value;
}

//  reads the data member qreal QQuickLabelPrivate::ExtraData::bottomInset
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickLabelPrivate9ExtraData11bottomInset(
    QQuickLabelPrivate::ExtraData *self) {
  return self->bottomInset;
}

//  writes the data member qreal QQuickLabelPrivate::ExtraData::bottomInset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData11bottomInset(
    QQuickLabelPrivate::ExtraData *self,
    qreal value) {
  self->bottomInset = value;
}

//  reads the data member QFont QQuickLabelPrivate::ExtraData::requestedFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QQuickLabelPrivate9ExtraData13requestedFont(
    QQuickLabelPrivate::ExtraData *self) {
  return &self->requestedFont;
}

//  writes the data member QFont QQuickLabelPrivate::ExtraData::requestedFont
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickLabelPrivate9ExtraData13requestedFont(
    QQuickLabelPrivate::ExtraData *self,
    const QFont *value) {
  self->requestedFont = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickLabelPrivate::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickLabelPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickLabelPrivate::ExtraData>());
}
