//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstyledtext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstyledtext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickStyledTextImgTag::QQuickStyledTextImgTag()
extern "C" Q_DECL_EXPORT
QQuickStyledTextImgTag *ritual_ZN22QQuickStyledTextImgTagC1Ev() {
  return new QQuickStyledTextImgTag();
}

//  QQuickStyledTextImgTag::~QQuickStyledTextImgTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickStyledTextImgTagD1Ev(QQuickStyledTextImgTag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  reads the data member QUrl QQuickStyledTextImgTag::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_22QQuickStyledTextImgTag3url(QQuickStyledTextImgTag *self) {
  return &self->url;
}

//  writes the data member QUrl QQuickStyledTextImgTag::url
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStyledTextImgTag3url(
    QQuickStyledTextImgTag *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member QPointF QQuickStyledTextImgTag::pos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QQuickStyledTextImgTag3pos(
    QQuickStyledTextImgTag *self) {
  return &self->pos;
}

//  writes the data member QPointF QQuickStyledTextImgTag::pos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStyledTextImgTag3pos(
    QQuickStyledTextImgTag *self,
    const QPointF *value) {
  self->pos = *value;
}

//  reads the data member QSize QQuickStyledTextImgTag::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QQuickStyledTextImgTag4size(
    QQuickStyledTextImgTag *self) {
  return &self->size;
}

//  writes the data member QSize QQuickStyledTextImgTag::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStyledTextImgTag4size(
    QQuickStyledTextImgTag *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member int QQuickStyledTextImgTag::position
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickStyledTextImgTag8position(
    QQuickStyledTextImgTag *self) {
  return self->position;
}

//  writes the data member int QQuickStyledTextImgTag::position
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStyledTextImgTag8position(
    QQuickStyledTextImgTag *self,
    int value) {
  self->position = value;
}

//  reads the data member Align QQuickStyledTextImgTag::align
extern "C" Q_DECL_EXPORT
QQuickStyledTextImgTag::Align ritual_get_22QQuickStyledTextImgTag5align(
    QQuickStyledTextImgTag *self) {
  return self->align;
}

//  writes the data member Align QQuickStyledTextImgTag::align
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickStyledTextImgTag5align(
    QQuickStyledTextImgTag *self,
    QQuickStyledTextImgTag::Align value) {
  self->align = value;
}

//  QList<QQuickStyledTextImgTag *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickStyledTextImgTag *> *ritual_list_make_QQuickStyledTextImgTag_ptr() {
  return new QList<QQuickStyledTextImgTag *>();
}

//  void QList<QQuickStyledTextImgTag *>::append(const QQuickStyledTextImgTag
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickStyledTextImgTag_ptr(
    QList<QQuickStyledTextImgTag *> *self,
    QQuickStyledTextImgTag *element) {
  self->append(element);
}

//  qsizetype QList<QQuickStyledTextImgTag *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickStyledTextImgTag_ptr(
    const QList<QQuickStyledTextImgTag *> *self) {
  return self->size();
}

//  const QQuickStyledTextImgTag * &QList<QQuickStyledTextImgTag
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickStyledTextImgTag *ritual_list_at_QQuickStyledTextImgTag_ptr(
    const QList<QQuickStyledTextImgTag *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickStyledTextImgTag *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickStyledTextImgTag_ptr(
    QList<QQuickStyledTextImgTag *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStyledTextImgTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStyledTextImgTag() {
  return new QMetaType(QMetaType::fromType<QQuickStyledTextImgTag>());
}

//  the QMetaType of QList<QQuickStyledTextImgTag *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickStyledTextImgTag_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickStyledTextImgTag *>>());
}

//  the QMetaSequence of QList<QQuickStyledTextImgTag *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickStyledTextImgTag_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickStyledTextImgTag *>>());
}
