//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/barrenderitem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/barrenderitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/abstractrenderitem_p.h>
#include <QtDataVisualization/private/barrenderitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/data/abstractrenderitem.cpp, line 8, as _ZN18AbstractRenderItemC2Ev
inline AbstractRenderItem::AbstractRenderItem()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 23, as _ZN13BarRenderItemD1Ev
inline BarRenderItem::~BarRenderItem()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/abstractrenderitem.cpp, line 12, as _ZN18AbstractRenderItemC2ERKS_
inline AbstractRenderItem::AbstractRenderItem(const AbstractRenderItem &other)
{
    m_translation = other.m_translation;
    m_rotation = other.m_rotation;
}

//  from ../qtdatavis3d/src/datavisualization/data/abstractrenderitem.cpp, line 18, as _ZN18AbstractRenderItemD2Ev
inline AbstractRenderItem::~AbstractRenderItem()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 8, as _ZN13BarRenderItemC1Ev
inline BarRenderItem::BarRenderItem()
    : AbstractRenderItem(),
      m_value(0),
      m_height(0.0f)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 15, as _ZN13BarRenderItemC1ERKS_
inline BarRenderItem::BarRenderItem(const BarRenderItem &other)
    : AbstractRenderItem(other)
{
    m_value = other.m_value;
    m_position = other.m_position;
    m_height = other.m_height;
}
//  -----------------------------------------------------------------------

//  BarRenderItem::BarRenderItem()
extern "C" Q_DECL_EXPORT
BarRenderItem *ritual_ZN13BarRenderItemC1Ev() {
  return new BarRenderItem();
}

//  BarRenderItem::BarRenderItem(const BarRenderItem &other)
extern "C" Q_DECL_EXPORT
BarRenderItem *ritual_ZN13BarRenderItemC1ERKS_(const BarRenderItem *other) {
  return new BarRenderItem(*other);
}

//  BarRenderItem &BarRenderItem::operator=(const BarRenderItem &a0)
extern "C" Q_DECL_EXPORT
BarRenderItem *ritual_ZN13BarRenderItemaSERKS_(
    BarRenderItem *self,
    const BarRenderItem *a0) {
  return &(self->operator=(*a0));
}

//  BarRenderItem::~BarRenderItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarRenderItemD1Ev(BarRenderItem *self) {
  delete self;
}

//  void BarRenderItem::setPosition(const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarRenderItem11setPositionERK6QPoint(
    BarRenderItem *self,
    const QPoint *pos) {
  self->setPosition(*pos);
}

//  const QPoint &BarRenderItem::position() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK13BarRenderItem8positionEv(const BarRenderItem *self) {
  return new QPoint(self->position());
}

//  void BarRenderItem::setValue(float value)
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarRenderItem8setValueEf(BarRenderItem *self, float value) {
  self->setValue(value);
}

//  float BarRenderItem::value() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13BarRenderItem5valueEv(const BarRenderItem *self) {
  return self->value();
}

//  void BarRenderItem::setHeight(GLfloat height)
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarRenderItem9setHeightEf(
    BarRenderItem *self,
    GLfloat height) {
  self->setHeight(height);
}

//  GLfloat BarRenderItem::height() const
extern "C" Q_DECL_EXPORT
GLfloat ritual_ZNK13BarRenderItem6heightEv(const BarRenderItem *self) {
  return self->height();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float BarRenderItem::m_value
extern "C" Q_DECL_EXPORT
float ritual_get_13BarRenderItem7m_value(BarRenderItem *self) {
  return self->m_value;
}

//  writes the data member float BarRenderItem::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_13BarRenderItem7m_value(BarRenderItem *self, float value) {
  self->m_value = value;
}

//  reads the data member QPoint BarRenderItem::m_position
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_13BarRenderItem10m_position(BarRenderItem *self) {
  return &self->m_position;
}

//  writes the data member QPoint BarRenderItem::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_13BarRenderItem10m_position(
    BarRenderItem *self,
    const QPoint *value) {
  self->m_position = *value;
}

//  reads the data member GLfloat BarRenderItem::m_height
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_13BarRenderItem8m_height(BarRenderItem *self) {
  return self->m_height;
}

//  writes the data member GLfloat BarRenderItem::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_13BarRenderItem8m_height(
    BarRenderItem *self,
    GLfloat value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QList<BarRenderItem>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<BarRenderItem>> *ritual_list_make_QList_BarRenderItem() {
  return new QList<QList<BarRenderItem>>();
}

//  void QList<QList<BarRenderItem>>::append(const QList<BarRenderItem>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_BarRenderItem(
    QList<QList<BarRenderItem>> *self,
    const QList<BarRenderItem> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<BarRenderItem>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_BarRenderItem(
    const QList<QList<BarRenderItem>> *self) {
  return self->size();
}

//  const QList<BarRenderItem> &QList<QList<BarRenderItem>>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QList<BarRenderItem> *ritual_list_at_QList_BarRenderItem(
    const QList<QList<BarRenderItem>> *self,
    long long index) {
  return new QList<BarRenderItem>(self->at(index));
}

//  QList<QList<BarRenderItem>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_BarRenderItem(
    QList<QList<BarRenderItem>> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of BarRenderItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BarRenderItem() {
  return new QMetaType(QMetaType::fromType<BarRenderItem>());
}

//  the QMetaType of QList<QList<BarRenderItem>>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_BarRenderItem() {
  return new QMetaType(QMetaType::fromType<QList<QList<BarRenderItem>>>());
}

//  the QMetaSequence of QList<QList<BarRenderItem>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_BarRenderItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<BarRenderItem>>>());
}
