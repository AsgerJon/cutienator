//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/barrenderitem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/barrenderitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/barrenderitem_p.h>
#include <QtDataVisualization/private/labelitem_p.h>
#include <QtDataVisualization/private/abstractrenderitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 8, as _ZN13BarRenderItemC2Ev
inline BarRenderItem::BarRenderItem()
    : AbstractRenderItem(),
      m_value(0),
      m_height(0.0f)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 40, as _ZN18BarRenderSliceItemD1Ev
inline BarRenderSliceItem::~BarRenderSliceItem()
{
    delete m_sliceLabelItem;
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 15, as _ZN13BarRenderItemC2ERKS_
inline BarRenderItem::BarRenderItem(const BarRenderItem &other)
    : AbstractRenderItem(other)
{
    m_value = other.m_value;
    m_position = other.m_position;
    m_height = other.m_height;
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 14, as _ZN9LabelItemD1Ev
inline LabelItem::~LabelItem()
{
    clear();
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 8, as _ZN9LabelItemC1Ev
inline LabelItem::LabelItem()
    : m_size(QSize(0, 0)),
      m_textureId(0)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 40, as _ZN9LabelItem5clearEv
inline void LabelItem::clear()
{
    if (m_textureId && QOpenGLContext::currentContext())
        QOpenGLContext::currentContext()->functions()->glDeleteTextures(1, &m_textureId);
    m_textureId = 0;
    m_size = QSize(0, 0);
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 23, as _ZN13BarRenderItemD2Ev
inline BarRenderItem::~BarRenderItem()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/abstractrenderitem.cpp, line 8, as _ZN18AbstractRenderItemC2Ev
inline AbstractRenderItem::AbstractRenderItem()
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

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 27, as _ZN18BarRenderSliceItemC1Ev
inline BarRenderSliceItem::BarRenderSliceItem()
    : BarRenderItem(),
      m_sliceLabelItem(0)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 33, as _ZN18BarRenderSliceItemC1ERKS_
inline BarRenderSliceItem::BarRenderSliceItem(const BarRenderSliceItem &other)
    : BarRenderItem(other)
{
    m_sliceLabel = other.m_sliceLabel;
    m_sliceLabelItem = 0;
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 45, as _ZN18BarRenderSliceItem7setItemERK13BarRenderItem
inline void BarRenderSliceItem::setItem(const BarRenderItem &renderItem)
{
    m_translation = renderItem.translation();
    m_rotation = renderItem.rotation();
    m_value = renderItem.value();
    m_position = renderItem.position();
    m_height = renderItem.height();
    m_sliceLabel = QString();
    delete m_sliceLabelItem;
    m_sliceLabelItem = 0;
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 57, as _ZN18BarRenderSliceItem14sliceLabelItemEv
inline LabelItem &BarRenderSliceItem::sliceLabelItem()
{
    if (!m_sliceLabelItem)
        m_sliceLabelItem = new LabelItem;
    return *m_sliceLabelItem;
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 64, as _ZN18BarRenderSliceItem13setSliceLabelERK7QString
inline void BarRenderSliceItem::setSliceLabel(const QString &label)
{
    if (m_sliceLabelItem)
        m_sliceLabelItem->clear();
    m_sliceLabel = label;
}

//  from ../qtdatavis3d/src/datavisualization/data/barrenderitem.cpp, line 71, as _ZNK18BarRenderSliceItem10sliceLabelEv
inline const QString &BarRenderSliceItem::sliceLabel() const
{
    return m_sliceLabel;
}
//  -----------------------------------------------------------------------

//  BarRenderSliceItem::BarRenderSliceItem()
extern "C" Q_DECL_EXPORT
BarRenderSliceItem *ritual_ZN18BarRenderSliceItemC1Ev() {
  return new BarRenderSliceItem();
}

//  BarRenderSliceItem::BarRenderSliceItem(const BarRenderSliceItem &other)
extern "C" Q_DECL_EXPORT
BarRenderSliceItem *ritual_ZN18BarRenderSliceItemC1ERKS_(
    const BarRenderSliceItem *other) {
  return new BarRenderSliceItem(*other);
}

//  BarRenderSliceItem &BarRenderSliceItem::operator=(const
//      BarRenderSliceItem &other)
extern "C" Q_DECL_EXPORT
BarRenderSliceItem *ritual_ZN18BarRenderSliceItemaSERKS_(
    BarRenderSliceItem *self,
    const BarRenderSliceItem *other) {
  return &(self->operator=(*other));
}

//  BarRenderSliceItem::~BarRenderSliceItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN18BarRenderSliceItemD1Ev(BarRenderSliceItem *self) {
  delete self;
}

//  void BarRenderSliceItem::setItem(const BarRenderItem &renderItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18BarRenderSliceItem7setItemERK13BarRenderItem(
    BarRenderSliceItem *self,
    const BarRenderItem *renderItem) {
  self->setItem(*renderItem);
}

//  LabelItem &BarRenderSliceItem::sliceLabelItem()
extern "C" Q_DECL_EXPORT
LabelItem *ritual_ZN18BarRenderSliceItem14sliceLabelItemEv(
    BarRenderSliceItem *self) {
  return &(self->sliceLabelItem());
}

//  void BarRenderSliceItem::setSliceLabel(const QString &label)
extern "C" Q_DECL_EXPORT
void ritual_ZN18BarRenderSliceItem13setSliceLabelERK7QString(
    BarRenderSliceItem *self,
    const QString *label) {
  self->setSliceLabel(*label);
}

//  const QString &BarRenderSliceItem::sliceLabel() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18BarRenderSliceItem10sliceLabelEv(
    const BarRenderSliceItem *self) {
  return new QString(self->sliceLabel());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QString BarRenderSliceItem::m_sliceLabel
extern "C" Q_DECL_EXPORT
QString *ritual_get_18BarRenderSliceItem12m_sliceLabel(
    BarRenderSliceItem *self) {
  return new QString(self->m_sliceLabel);
}

//  writes the data member QString BarRenderSliceItem::m_sliceLabel
extern "C" Q_DECL_EXPORT
void ritual_set_18BarRenderSliceItem12m_sliceLabel(
    BarRenderSliceItem *self,
    const QString *value) {
  self->m_sliceLabel = *value;
}

//  reads the data member LabelItem * BarRenderSliceItem::m_sliceLabelItem
extern "C" Q_DECL_EXPORT
LabelItem *ritual_get_18BarRenderSliceItem16m_sliceLabelItem(
    BarRenderSliceItem *self) {
  return self->m_sliceLabelItem;
}

//  writes the data member LabelItem * BarRenderSliceItem::m_sliceLabelItem
extern "C" Q_DECL_EXPORT
void ritual_set_18BarRenderSliceItem16m_sliceLabelItem(
    BarRenderSliceItem *self,
    LabelItem *value) {
  self->m_sliceLabelItem = value;
}

//  reads the data member bool BarRenderSliceItem::m_isNull
extern "C" Q_DECL_EXPORT
bool ritual_get_18BarRenderSliceItem8m_isNull(BarRenderSliceItem *self) {
  return self->m_isNull;
}

//  writes the data member bool BarRenderSliceItem::m_isNull
extern "C" Q_DECL_EXPORT
void ritual_set_18BarRenderSliceItem8m_isNull(
    BarRenderSliceItem *self,
    bool value) {
  self->m_isNull = value;
}

//  QList<BarRenderSliceItem>::QList()
extern "C" Q_DECL_EXPORT
QList<BarRenderSliceItem> *ritual_list_make_BarRenderSliceItem() {
  return new QList<BarRenderSliceItem>();
}

//  void QList<BarRenderSliceItem>::append(const BarRenderSliceItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_BarRenderSliceItem(
    QList<BarRenderSliceItem> *self,
    const BarRenderSliceItem *element) {
  self->append(*element);
}

//  qsizetype QList<BarRenderSliceItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_BarRenderSliceItem(
    const QList<BarRenderSliceItem> *self) {
  return self->size();
}

//  const BarRenderSliceItem &QList<BarRenderSliceItem>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
BarRenderSliceItem *ritual_list_at_BarRenderSliceItem(
    const QList<BarRenderSliceItem> *self,
    long long index) {
  return new BarRenderSliceItem(self->at(index));
}

//  QList<BarRenderSliceItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_BarRenderSliceItem(QList<BarRenderSliceItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of BarRenderSliceItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BarRenderSliceItem() {
  return new QMetaType(QMetaType::fromType<BarRenderSliceItem>());
}

//  the QMetaType of QList<BarRenderSliceItem>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_BarRenderSliceItem() {
  return new QMetaType(QMetaType::fromType<QList<BarRenderSliceItem>>());
}

//  the QMetaSequence of QList<BarRenderSliceItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_BarRenderSliceItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<BarRenderSliceItem>>());
}
