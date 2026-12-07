//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/labelitem_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/labelitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/labelitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 8, as _ZN9LabelItemC1Ev
inline LabelItem::LabelItem()
    : m_size(QSize(0, 0)),
      m_textureId(0)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 14, as _ZN9LabelItemD1Ev
inline LabelItem::~LabelItem()
{
    clear();
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 19, as _ZN9LabelItem7setSizeERK5QSize
inline void LabelItem::setSize(const QSize &size)
{
    m_size = size;
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 24, as _ZNK9LabelItem4sizeEv
inline QSize LabelItem::size() const
{
    return m_size;
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 29, as _ZN9LabelItem12setTextureIdEj
inline void LabelItem::setTextureId(GLuint textureId)
{
    QOpenGLContext::currentContext()->functions()->glDeleteTextures(1, &m_textureId);
    m_textureId = textureId;
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 35, as _ZNK9LabelItem9textureIdEv
inline GLuint LabelItem::textureId() const
{
    return m_textureId;
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 40, as _ZN9LabelItem5clearEv
inline void LabelItem::clear()
{
    if (m_textureId && QOpenGLContext::currentContext())
        QOpenGLContext::currentContext()->functions()->glDeleteTextures(1, &m_textureId);
    m_textureId = 0;
    m_size = QSize(0, 0);
}
//  -----------------------------------------------------------------------

//  LabelItem::LabelItem()
extern "C" Q_DECL_EXPORT
LabelItem *ritual_ZN9LabelItemC1Ev() {
  return new LabelItem();
}

//  LabelItem::~LabelItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN9LabelItemD1Ev(LabelItem *self) {
  delete self;
}

//  void LabelItem::setSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN9LabelItem7setSizeERK5QSize(
    LabelItem *self,
    const QSize *size) {
  self->setSize(*size);
}

//  QSize LabelItem::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9LabelItem4sizeEv(const LabelItem *self) {
  return new QSize(self->size());
}

//  void LabelItem::setTextureId(GLuint textureId)
extern "C" Q_DECL_EXPORT
void ritual_ZN9LabelItem12setTextureIdEj(LabelItem *self, GLuint textureId) {
  self->setTextureId(textureId);
}

//  GLuint LabelItem::textureId() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK9LabelItem9textureIdEv(const LabelItem *self) {
  return self->textureId();
}

//  void LabelItem::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9LabelItem5clearEv(LabelItem *self) {
  self->clear();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QSize LabelItem::m_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_9LabelItem6m_size(LabelItem *self) {
  return &self->m_size;
}

//  writes the data member QSize LabelItem::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_9LabelItem6m_size(LabelItem *self, const QSize *value) {
  self->m_size = *value;
}

//  reads the data member GLuint LabelItem::m_textureId
extern "C" Q_DECL_EXPORT
GLuint ritual_get_9LabelItem11m_textureId(LabelItem *self) {
  return self->m_textureId;
}

//  writes the data member GLuint LabelItem::m_textureId
extern "C" Q_DECL_EXPORT
void ritual_set_9LabelItem11m_textureId(LabelItem *self, GLuint value) {
  self->m_textureId = value;
}

//  QList<LabelItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<LabelItem *> *ritual_list_make_LabelItem_ptr() {
  return new QList<LabelItem *>();
}

//  void QList<LabelItem *>::append(const LabelItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_LabelItem_ptr(
    QList<LabelItem *> *self,
    LabelItem *element) {
  self->append(element);
}

//  qsizetype QList<LabelItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_LabelItem_ptr(const QList<LabelItem *> *self) {
  return self->size();
}

//  const LabelItem * &QList<LabelItem *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
LabelItem *ritual_list_at_LabelItem_ptr(
    const QList<LabelItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<LabelItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_LabelItem_ptr(QList<LabelItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of LabelItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_LabelItem() {
  return new QMetaType(QMetaType::fromType<LabelItem>());
}

//  the QMetaType of QList<LabelItem *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_LabelItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<LabelItem *>>());
}

//  the QMetaSequence of QList<LabelItem *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_LabelItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<LabelItem *>>());
}
