//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiVertexInputLayout, how the buffers of corners of a pipeline
//  are laid out: its bindings and its attributes. Qt declares it in
//  'rhi/qrhi.h' and takes its objects in
//  'QRhiGraphicsPipeline::setVertexInputLayout'. The dev tooling writes
//  no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiVertexInputLayout::QRhiVertexInputLayout()
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_cute_rhi_vertex_layout_new() {
  return new QRhiVertexInputLayout();
}

//  QRhiVertexInputLayout::QRhiVertexInputLayout(const
//      QRhiVertexInputLayout &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVertexInputLayout *ritual_cute_rhi_vertex_layout_copy(
    const QRhiVertexInputLayout *other) {
  return new QRhiVertexInputLayout(*other);
}

//  QRhiVertexInputLayout::~QRhiVertexInputLayout(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_layout_drop(QRhiVertexInputLayout *self) {
  delete self;
}

//  template<typename InputIterator> void
//      QRhiVertexInputLayout::setBindings(InputIterator first,
//      InputIterator last)
//  Python hands the addresses of 'count' bindings in an array; a copy of
//  each goes into the layout.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_layout_set_bindings(
    QRhiVertexInputLayout *self,
    const QRhiVertexInputBinding *const *list,
    int count) {
  QVarLengthArray<QRhiVertexInputBinding, 8> bindings;
  bindings.reserve(count);
  for (int i = 0; i < count; ++i)
    bindings.append(*list[i]);
  self->setBindings(bindings.cbegin(), bindings.cend());
}

//  const QRhiVertexInputBinding *QRhiVertexInputLayout::bindingAt(
//      qsizetype index) const
//  Gives a copy, which Python owns: Qt's pointer is into the layout, and
//  is good only until the layout changes. Python has made sure of
//  'index'.
extern "C" Q_DECL_EXPORT
QRhiVertexInputBinding *ritual_cute_rhi_vertex_layout_binding_at(
    const QRhiVertexInputLayout *self,
    qsizetype index) {
  return new QRhiVertexInputBinding(*self->bindingAt(index));
}

//  qsizetype QRhiVertexInputLayout::bindingCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_vertex_layout_binding_count(
    const QRhiVertexInputLayout *self) {
  return self->bindingCount();
}

//  template<typename InputIterator> void
//      QRhiVertexInputLayout::setAttributes(InputIterator first,
//      InputIterator last)
//  Python hands the addresses of 'count' attributes in an array; a copy
//  of each goes into the layout.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vertex_layout_set_attributes(
    QRhiVertexInputLayout *self,
    const QRhiVertexInputAttribute *const *list,
    int count) {
  QVarLengthArray<QRhiVertexInputAttribute, 8> attributes;
  attributes.reserve(count);
  for (int i = 0; i < count; ++i)
    attributes.append(*list[i]);
  self->setAttributes(attributes.cbegin(), attributes.cend());
}

//  const QRhiVertexInputAttribute *QRhiVertexInputLayout::attributeAt(
//      qsizetype index) const
//  Gives a copy, which Python owns; see 'binding_at'.
extern "C" Q_DECL_EXPORT
QRhiVertexInputAttribute *ritual_cute_rhi_vertex_layout_attribute_at(
    const QRhiVertexInputLayout *self,
    qsizetype index) {
  return new QRhiVertexInputAttribute(*self->attributeAt(index));
}

//  qsizetype QRhiVertexInputLayout::attributeCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_vertex_layout_attribute_count(
    const QRhiVertexInputLayout *self) {
  return self->attributeCount();
}

//  bool operator==(const QRhiVertexInputLayout &a, const
//      QRhiVertexInputLayout &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_vertex_layout_equal(
    const QRhiVertexInputLayout *a,
    const QRhiVertexInputLayout *b) {
  return *a == *b;
}

//  the QMetaType of QRhiVertexInputLayout,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVertexInputLayout() {
  return new QMetaType(QMetaType::fromType<QRhiVertexInputLayout>());
}

