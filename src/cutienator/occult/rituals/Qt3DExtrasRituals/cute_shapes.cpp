//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P247): whether a shape of Qt3DExtras has the parts Qt takes it to have,
//  and the corners of a cone with one cap.
#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qgeometry.h>
#include <Qt3DCore/qgeometryview.h>
#include <Qt3DRender/qgeometryrenderer.h>
#include <Qt3DExtras/qconegeometry.h>

//  Whether a mesh, or a geometry view, has the parts it was made with. As
//  'QConeMesh::rings' is static_cast<QConeGeometryView *>(view())->rings(),
//  and that one asks static_cast<QConeGeometry *>(geometry()), so it is for
//  each shape, by the names of its three classes. A QExtrudedTextMesh has a
//  geometry and no view. See 'ShapeUgly'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_shape_is_whole(const QObject *self) {
  const QMetaObject *type = self->metaObject();
  QByteArrayView name;
  for (; type; type = type->superClass()) {
    name = type->className();
    if (name.startsWith("Qt3DExtras::Q"))
      break;
  }
  if (!type)
    return true;
  const Qt3DCore::QGeometryView *view = nullptr;
  const Qt3DCore::QGeometry *geometry = nullptr;
  QByteArray wanted;
  if (name.endsWith("GeometryView")) {
    view = static_cast<const Qt3DCore::QGeometryView *>(self);
    wanted = name.chopped(4).toByteArray();
  } else if (name.endsWith("Mesh")) {
    const auto *mesh =
        static_cast<const Qt3DRender::QGeometryRenderer *>(self);
    wanted = name.chopped(4).toByteArray();
    wanted.append("Geometry");
    view = mesh->view();
    if (name == "Qt3DExtras::QExtrudedTextMesh")
      geometry = mesh->geometry();
    else if (!view || !view->inherits(QByteArray(wanted).append("View")))
      return false;
  } else {
    return true;
  }
  if (!geometry && view)
    geometry = view->geometry();
  return geometry && geometry->inherits(wanted.constData());
}

//  Numbers the corners of a cone anew, or with 'again' false mends only what
//  Qt has just numbered. Qt leaves the numbers as they are as a cap is taken
//  off, and with the top cap alone it numbers the corners behind it: either
//  way some of them are past the last, and what reads them reads past the
//  end of the buffer.
extern "C" Q_DECL_EXPORT
void ritual_cute_cone_number(Qt3DExtras::QConeGeometry *self, bool again) {
  if (again)
    self->updateIndices();
  if (!self->hasTopEndcap() || self->hasBottomEndcap())
    return;
  Qt3DCore::QBuffer *const buffer = self->indexAttribute()->buffer();
  QByteArray bytes = buffer->data();
  const int slices = self->slices();
  const int middle = self->rings() * (slices + 1);
  const qsizetype count = bytes.size() / qsizetype(sizeof(quint16));
  if (count < 3 * qsizetype(slices))
    return;
  auto *next = reinterpret_cast<quint16 *>(bytes.data())
      + count - 3 * qsizetype(slices);
  for (int slice = 0; slice < slices; ++slice) {
    *next++ = quint16(middle);
    *next++ = quint16(middle + slice + 1);
    *next++ = quint16(middle + (slice ? slice : slices));
  }
  buffer->setData(bytes);
}
