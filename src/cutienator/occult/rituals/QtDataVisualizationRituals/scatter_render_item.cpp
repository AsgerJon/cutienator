//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/scatterrenderitem_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/scatterrenderitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/abstractrenderitem_p.h>
#include <QtDataVisualization/private/scatterrenderitem_p.h>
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

//  from ../qtdatavis3d/src/datavisualization/data/scatterrenderitem.cpp, line 21, as _ZN17ScatterRenderItemD1Ev
inline ScatterRenderItem::~ScatterRenderItem()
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

//  from ../qtdatavis3d/src/datavisualization/data/scatterrenderitem.cpp, line 8, as _ZN17ScatterRenderItemC1Ev
inline ScatterRenderItem::ScatterRenderItem()
    : AbstractRenderItem(),
      m_visible(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/scatterrenderitem.cpp, line 14, as _ZN17ScatterRenderItemC1ERKS_
inline ScatterRenderItem::ScatterRenderItem(const ScatterRenderItem &other)
    : AbstractRenderItem(other)
{
    m_position = other.m_position;
    m_visible = other.m_visible;
}
//  -----------------------------------------------------------------------

//  ScatterRenderItem::ScatterRenderItem()
extern "C" Q_DECL_EXPORT
ScatterRenderItem *ritual_ZN17ScatterRenderItemC1Ev() {
  return new ScatterRenderItem();
}

//  ScatterRenderItem::ScatterRenderItem(const ScatterRenderItem &other)
extern "C" Q_DECL_EXPORT
ScatterRenderItem *ritual_ZN17ScatterRenderItemC1ERKS_(
    const ScatterRenderItem *other) {
  return new ScatterRenderItem(*other);
}

//  ScatterRenderItem &ScatterRenderItem::operator=(const ScatterRenderItem
//      &a0)
extern "C" Q_DECL_EXPORT
ScatterRenderItem *ritual_ZN17ScatterRenderItemaSERKS_(
    ScatterRenderItem *self,
    const ScatterRenderItem *a0) {
  return &(self->operator=(*a0));
}

//  ScatterRenderItem::~ScatterRenderItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterRenderItemD1Ev(ScatterRenderItem *self) {
  delete self;
}

//  const QVector3D &ScatterRenderItem::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17ScatterRenderItem8positionEv(
    const ScatterRenderItem *self) {
  return new QVector3D(self->position());
}

//  void ScatterRenderItem::setPosition(const QVector3D &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterRenderItem11setPositionERK9QVector3D(
    ScatterRenderItem *self,
    const QVector3D *pos) {
  self->setPosition(*pos);
}

//  bool ScatterRenderItem::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17ScatterRenderItem9isVisibleEv(
    const ScatterRenderItem *self) {
  return self->isVisible();
}

//  void ScatterRenderItem::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterRenderItem10setVisibleEb(
    ScatterRenderItem *self,
    bool visible) {
  self->setVisible(visible);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QVector3D ScatterRenderItem::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_17ScatterRenderItem10m_position(
    ScatterRenderItem *self) {
  return &self->m_position;
}

//  writes the data member QVector3D ScatterRenderItem::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterRenderItem10m_position(
    ScatterRenderItem *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member bool ScatterRenderItem::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_17ScatterRenderItem9m_visible(ScatterRenderItem *self) {
  return self->m_visible;
}

//  writes the data member bool ScatterRenderItem::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterRenderItem9m_visible(
    ScatterRenderItem *self,
    bool value) {
  self->m_visible = value;
}

//  QList<ScatterRenderItem>::QList()
extern "C" Q_DECL_EXPORT
QList<ScatterRenderItem> *ritual_list_make_ScatterRenderItem() {
  return new QList<ScatterRenderItem>();
}

//  void QList<ScatterRenderItem>::append(const ScatterRenderItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_ScatterRenderItem(
    QList<ScatterRenderItem> *self,
    const ScatterRenderItem *element) {
  self->append(*element);
}

//  qsizetype QList<ScatterRenderItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_ScatterRenderItem(
    const QList<ScatterRenderItem> *self) {
  return self->size();
}

//  const ScatterRenderItem &QList<ScatterRenderItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
ScatterRenderItem *ritual_list_at_ScatterRenderItem(
    const QList<ScatterRenderItem> *self,
    long long index) {
  return new ScatterRenderItem(self->at(index));
}

//  QList<ScatterRenderItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_ScatterRenderItem(QList<ScatterRenderItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ScatterRenderItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ScatterRenderItem() {
  return new QMetaType(QMetaType::fromType<ScatterRenderItem>());
}

//  the QMetaType of QList<ScatterRenderItem>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_ScatterRenderItem() {
  return new QMetaType(QMetaType::fromType<QList<ScatterRenderItem>>());
}

//  the QMetaSequence of QList<ScatterRenderItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_ScatterRenderItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<ScatterRenderItem>>());
}
