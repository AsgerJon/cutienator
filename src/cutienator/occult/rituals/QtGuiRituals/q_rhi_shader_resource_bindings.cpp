//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiShaderResourceBindings, an eldritch class: all that the
//  shaders of a pipeline read or write, binding by binding. Qt declares
//  it in 'rhi/qrhi.h' and hands out its objects by
//  'QRhi::newShaderResourceBindings'. The dev tooling writes no ritual
//  file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>
#include <QtCore/qvarlengtharray.h>

//  template<typename InputIterator> void
//      QRhiShaderResourceBindings::setBindings(InputIterator first,
//      InputIterator last)
//  Python hands the addresses of 'count' bindings in an array; a copy of
//  each goes into the object.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_bindings_set_bindings(
    QRhiShaderResourceBindings *self,
    const QRhiShaderResourceBinding *const *list,
    int count) {
  QVarLengthArray<QRhiShaderResourceBinding, 12> bindings;
  bindings.reserve(count);
  for (int i = 0; i < count; ++i)
    bindings.append(*list[i]);
  self->setBindings(bindings.cbegin(), bindings.cend());
}

//  const QRhiShaderResourceBinding
//      *QRhiShaderResourceBindings::bindingAt(qsizetype index) const
//  Gives a copy, which Python owns: Qt's pointer is into the object, and
//  is good only until its bindings change. Python has made sure of
//  'index'.
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_bindings_binding_at(
    const QRhiShaderResourceBindings *self,
    qsizetype index) {
  return new QRhiShaderResourceBinding(*self->bindingAt(index));
}

//  qsizetype QRhiShaderResourceBindings::bindingCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_rhi_bindings_binding_count(
    const QRhiShaderResourceBindings *self) {
  return self->bindingCount();
}

//  bool QRhiShaderResourceBindings::isLayoutCompatible(const
//      QRhiShaderResourceBindings *other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_bindings_is_layout_compatible(
    const QRhiShaderResourceBindings *self,
    const QRhiShaderResourceBindings *other) {
  return self->isLayoutCompatible(other);
}

//  QVector<quint32>
//      QRhiShaderResourceBindings::serializedLayoutDescription() const
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_cute_rhi_bindings_serialized_layout_description(
    const QRhiShaderResourceBindings *self) {
  return new QList<quint32>(self->serializedLayoutDescription());
}

//  bool QRhiShaderResourceBindings::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_bindings_create(QRhiShaderResourceBindings *self) {
  return self->create();
}

//  void QRhiShaderResourceBindings::updateResources(UpdateFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_bindings_update_resources(
    QRhiShaderResourceBindings *self,
    int flags) {
  self->updateResources(
      QRhiShaderResourceBindings::UpdateFlags::fromInt(flags));
}
