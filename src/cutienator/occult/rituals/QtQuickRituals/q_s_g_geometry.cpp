//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, rituals for functions the generator leaves out: 2. Kept as it is
//  when the generator runs again.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>
#include <QtCore/qrect.h>

//  const AttributeSet &QSGGeometry::defaultAttributes_Point2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry25defaultAttributes_Point2DEv() {
  return new QSGGeometry::AttributeSet(
      QSGGeometry::defaultAttributes_Point2D());
}

//  const AttributeSet &QSGGeometry::defaultAttributes_TexturedPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry33defaultAttributes_TexturedPoint2DEv() {
  return new QSGGeometry::AttributeSet(
      QSGGeometry::defaultAttributes_TexturedPoint2D());
}

//  const AttributeSet &QSGGeometry::defaultAttributes_ColoredPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_ZN11QSGGeometry32defaultAttributes_ColoredPoint2DEv() {
  return new QSGGeometry::AttributeSet(
      QSGGeometry::defaultAttributes_ColoredPoint2D());
}

//  QSGGeometry::QSGGeometry(const QSGGeometry::AttributeSet &attribs, int
//      vertexCount, int indexCount, int indexType)
extern "C" Q_DECL_EXPORT
QSGGeometry *ritual_ZN11QSGGeometryC1ERKNS_12AttributeSetEiii(
    const QSGGeometry::AttributeSet *attribs,
    int vertexCount,
    int indexCount,
    int indexType) {
  return new QSGGeometry(*attribs, vertexCount, indexCount, indexType);
}

//  QSGGeometry::~QSGGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometryD1Ev(QSGGeometry *self) {
  delete self;
}

//  void QSGGeometry::setDrawingMode(unsigned int mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry14setDrawingModeEj(
    QSGGeometry *self,
    unsigned int mode) {
  self->setDrawingMode(mode);
}

//  unsigned int QSGGeometry::drawingMode() const
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZNK11QSGGeometry11drawingModeEv(
    const QSGGeometry *self) {
  return self->drawingMode();
}

//  void QSGGeometry::allocate(int vertexCount, int indexCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry8allocateEii(
    QSGGeometry *self,
    int vertexCount,
    int indexCount) {
  self->allocate(vertexCount, indexCount);
}

//  int QSGGeometry::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry11vertexCountEv(const QSGGeometry *self) {
  return self->vertexCount();
}

//  void QSGGeometry::setVertexCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry14setVertexCountEi(QSGGeometry *self, int count) {
  self->setVertexCount(count);
}

//  void *QSGGeometry::vertexData()
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QSGGeometry10vertexDataEv(QSGGeometry *self) {
  return self->vertexData();
}

//  Point2D *QSGGeometry::vertexDataAsPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::Point2D *ritual_ZN11QSGGeometry19vertexDataAsPoint2DEv(
    QSGGeometry *self) {
  return self->vertexDataAsPoint2D();
}

//  TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::TexturedPoint2D *ritual_ZN11QSGGeometry27vertexDataAsTexturedPoint2DEv(
    QSGGeometry *self) {
  return self->vertexDataAsTexturedPoint2D();
}

//  ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::ColoredPoint2D *ritual_ZN11QSGGeometry26vertexDataAsColoredPoint2DEv(
    QSGGeometry *self) {
  return self->vertexDataAsColoredPoint2D();
}

//  const void *QSGGeometry::vertexData() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK11QSGGeometry10vertexDataEv(const QSGGeometry *self) {
  return self->vertexData();
}

//  const Point2D *QSGGeometry::vertexDataAsPoint2D() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::Point2D *ritual_ZNK11QSGGeometry19vertexDataAsPoint2DEv(
    const QSGGeometry *self) {
  return self->vertexDataAsPoint2D();
}

//  const TexturedPoint2D *QSGGeometry::vertexDataAsTexturedPoint2D() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::TexturedPoint2D *ritual_ZNK11QSGGeometry27vertexDataAsTexturedPoint2DEv(
    const QSGGeometry *self) {
  return self->vertexDataAsTexturedPoint2D();
}

//  const ColoredPoint2D *QSGGeometry::vertexDataAsColoredPoint2D() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::ColoredPoint2D *ritual_ZNK11QSGGeometry26vertexDataAsColoredPoint2DEv(
    const QSGGeometry *self) {
  return self->vertexDataAsColoredPoint2D();
}

//  int QSGGeometry::indexType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry9indexTypeEv(const QSGGeometry *self) {
  return self->indexType();
}

//  int QSGGeometry::indexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry10indexCountEv(const QSGGeometry *self) {
  return self->indexCount();
}

//  void QSGGeometry::setIndexCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry13setIndexCountEi(QSGGeometry *self, int count) {
  self->setIndexCount(count);
}

//  void *QSGGeometry::indexData()
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QSGGeometry9indexDataEv(QSGGeometry *self) {
  return self->indexData();
}

//  int QSGGeometry::sizeOfIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry11sizeOfIndexEv(const QSGGeometry *self) {
  return self->sizeOfIndex();
}

//  const void *QSGGeometry::indexData() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK11QSGGeometry9indexDataEv(const QSGGeometry *self) {
  return self->indexData();
}

//  const uint *QSGGeometry::indexDataAsUInt() const
extern "C" Q_DECL_EXPORT
const uint *ritual_ZNK11QSGGeometry15indexDataAsUIntEv(
    const QSGGeometry *self) {
  return self->indexDataAsUInt();
}

//  const quint16 *QSGGeometry::indexDataAsUShort() const
extern "C" Q_DECL_EXPORT
const quint16 *ritual_ZNK11QSGGeometry17indexDataAsUShortEv(
    const QSGGeometry *self) {
  return self->indexDataAsUShort();
}

//  int QSGGeometry::attributeCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry14attributeCountEv(const QSGGeometry *self) {
  return self->attributeCount();
}

//  const Attribute *QSGGeometry::attributes() const
extern "C" Q_DECL_EXPORT
const QSGGeometry::Attribute *ritual_ZNK11QSGGeometry10attributesEv(
    const QSGGeometry *self) {
  return self->attributes();
}

//  int QSGGeometry::sizeOfVertex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QSGGeometry12sizeOfVertexEv(const QSGGeometry *self) {
  return self->sizeOfVertex();
}

//  void QSGGeometry::updateRectGeometry(QSGGeometry *g, const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry18updateRectGeometryEPS_RK6QRectF(
    QSGGeometry *g,
    const QRectF *rect) {
  QSGGeometry::updateRectGeometry(g, *rect);
}

//  void QSGGeometry::updateTexturedRectGeometry(QSGGeometry *g, const QRectF
//      &rect, const QRectF &sourceRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry26updateTexturedRectGeometryEPS_RK6QRectFS3_(
    QSGGeometry *g,
    const QRectF *rect,
    const QRectF *sourceRect) {
  QSGGeometry::updateTexturedRectGeometry(g, *rect, *sourceRect);
}

//  void QSGGeometry::updateColoredRectGeometry(QSGGeometry *g, const QRectF
//      &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry25updateColoredRectGeometryEPS_RK6QRectF(
    QSGGeometry *g,
    const QRectF *rect) {
  QSGGeometry::updateColoredRectGeometry(g, *rect);
}

//  void QSGGeometry::setIndexDataPattern(DataPattern p)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry19setIndexDataPatternENS_11DataPatternE(
    QSGGeometry *self,
    QSGGeometry::DataPattern p) {
  self->setIndexDataPattern(p);
}

//  DataPattern QSGGeometry::indexDataPattern() const
extern "C" Q_DECL_EXPORT
QSGGeometry::DataPattern ritual_ZNK11QSGGeometry16indexDataPatternEv(
    const QSGGeometry *self) {
  return self->indexDataPattern();
}

//  void QSGGeometry::setVertexDataPattern(DataPattern p)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry20setVertexDataPatternENS_11DataPatternE(
    QSGGeometry *self,
    QSGGeometry::DataPattern p) {
  self->setVertexDataPattern(p);
}

//  DataPattern QSGGeometry::vertexDataPattern() const
extern "C" Q_DECL_EXPORT
QSGGeometry::DataPattern ritual_ZNK11QSGGeometry17vertexDataPatternEv(
    const QSGGeometry *self) {
  return self->vertexDataPattern();
}

//  void QSGGeometry::markIndexDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry18markIndexDataDirtyEv(QSGGeometry *self) {
  self->markIndexDataDirty();
}

//  void QSGGeometry::markVertexDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry19markVertexDataDirtyEv(QSGGeometry *self) {
  self->markVertexDataDirty();
}

//  float QSGGeometry::lineWidth() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK11QSGGeometry9lineWidthEv(const QSGGeometry *self) {
  return self->lineWidth();
}

//  void QSGGeometry::setLineWidth(float w)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry12setLineWidthEf(QSGGeometry *self, float w) {
  self->setLineWidth(w);
}

//  quint16 *QSGGeometry::indexDataAsUShort()
extern "C" Q_DECL_EXPORT
quint16 *ritual_ZN11QSGGeometry17indexDataAsUShortEv(
    QSGGeometry *self) {
  return self->indexDataAsUShort();
}

//  uint *QSGGeometry::indexDataAsUInt()
extern "C" Q_DECL_EXPORT
uint *ritual_ZN11QSGGeometry15indexDataAsUIntEv(
    QSGGeometry *self) {
  return self->indexDataAsUInt();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QSGGeometry::m_drawing_mode
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry14m_drawing_mode(QSGGeometry *self) {
  return self->m_drawing_mode;
}

//  writes the data member int QSGGeometry::m_drawing_mode
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14m_drawing_mode(QSGGeometry *self, int value) {
  self->m_drawing_mode = value;
}

//  reads the data member int QSGGeometry::m_vertex_count
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry14m_vertex_count(QSGGeometry *self) {
  return self->m_vertex_count;
}

//  writes the data member int QSGGeometry::m_vertex_count
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14m_vertex_count(QSGGeometry *self, int value) {
  self->m_vertex_count = value;
}

//  reads the data member int QSGGeometry::m_index_count
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry13m_index_count(QSGGeometry *self) {
  return self->m_index_count;
}

//  writes the data member int QSGGeometry::m_index_count
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry13m_index_count(QSGGeometry *self, int value) {
  self->m_index_count = value;
}

//  reads the data member int QSGGeometry::m_index_type
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry12m_index_type(QSGGeometry *self) {
  return self->m_index_type;
}

//  writes the data member int QSGGeometry::m_index_type
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry12m_index_type(QSGGeometry *self, int value) {
  self->m_index_type = value;
}

//  reads the data member const AttributeSet & QSGGeometry::m_attributes
extern "C" Q_DECL_EXPORT
QSGGeometry::AttributeSet *ritual_get_11QSGGeometry12m_attributes(
    QSGGeometry *self) {
  return new QSGGeometry::AttributeSet(self->m_attributes);
}

//  reads the data member void * QSGGeometry::m_data
extern "C" Q_DECL_EXPORT
void *ritual_get_11QSGGeometry6m_data(QSGGeometry *self) {
  return self->m_data;
}

//  writes the data member void * QSGGeometry::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry6m_data(QSGGeometry *self, void *value) {
  self->m_data = value;
}

//  reads the data member int QSGGeometry::m_index_data_offset
extern "C" Q_DECL_EXPORT
int ritual_get_11QSGGeometry19m_index_data_offset(QSGGeometry *self) {
  return self->m_index_data_offset;
}

//  writes the data member int QSGGeometry::m_index_data_offset
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry19m_index_data_offset(
    QSGGeometry *self,
    int value) {
  self->m_index_data_offset = value;
}

//  reads the data member QSGGeometryData * QSGGeometry::m_server_data
extern "C" Q_DECL_EXPORT
QSGGeometryData *ritual_get_11QSGGeometry13m_server_data(QSGGeometry *self) {
  return self->m_server_data;
}

//  writes the data member QSGGeometryData * QSGGeometry::m_server_data
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry13m_server_data(
    QSGGeometry *self,
    QSGGeometryData *value) {
  self->m_server_data = value;
}

//  reads the data member uint QSGGeometry::m_owns_data
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry11m_owns_data(QSGGeometry *self) {
  return self->m_owns_data;
}

//  writes the data member uint QSGGeometry::m_owns_data
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry11m_owns_data(QSGGeometry *self, uint value) {
  self->m_owns_data = value;
}

//  reads the data member uint QSGGeometry::m_index_usage_pattern
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry21m_index_usage_pattern(QSGGeometry *self) {
  return self->m_index_usage_pattern;
}

//  writes the data member uint QSGGeometry::m_index_usage_pattern
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry21m_index_usage_pattern(
    QSGGeometry *self,
    uint value) {
  self->m_index_usage_pattern = value;
}

//  reads the data member uint QSGGeometry::m_vertex_usage_pattern
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry22m_vertex_usage_pattern(QSGGeometry *self) {
  return self->m_vertex_usage_pattern;
}

//  writes the data member uint QSGGeometry::m_vertex_usage_pattern
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry22m_vertex_usage_pattern(
    QSGGeometry *self,
    uint value) {
  self->m_vertex_usage_pattern = value;
}

//  reads the data member uint QSGGeometry::m_dirty_index_data
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry18m_dirty_index_data(QSGGeometry *self) {
  return self->m_dirty_index_data;
}

//  writes the data member uint QSGGeometry::m_dirty_index_data
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry18m_dirty_index_data(
    QSGGeometry *self,
    uint value) {
  self->m_dirty_index_data = value;
}

//  reads the data member uint QSGGeometry::m_dirty_vertex_data
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry19m_dirty_vertex_data(QSGGeometry *self) {
  return self->m_dirty_vertex_data;
}

//  writes the data member uint QSGGeometry::m_dirty_vertex_data
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry19m_dirty_vertex_data(
    QSGGeometry *self,
    uint value) {
  self->m_dirty_vertex_data = value;
}

//  reads the data member uint QSGGeometry::m_reserved_bits
extern "C" Q_DECL_EXPORT
uint ritual_get_11QSGGeometry15m_reserved_bits(QSGGeometry *self) {
  return self->m_reserved_bits;
}

//  writes the data member uint QSGGeometry::m_reserved_bits
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry15m_reserved_bits(
    QSGGeometry *self,
    uint value) {
  self->m_reserved_bits = value;
}

//  reads the data member float QSGGeometry::m_line_width
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry12m_line_width(QSGGeometry *self) {
  return self->m_line_width;
}

//  writes the data member float QSGGeometry::m_line_width
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry12m_line_width(QSGGeometry *self, float value) {
  self->m_line_width = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry() {
  return new QMetaType(QMetaType::fromType<QSGGeometry>());
}
