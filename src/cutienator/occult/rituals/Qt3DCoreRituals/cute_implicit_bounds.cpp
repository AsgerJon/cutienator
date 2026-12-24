//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P286): the bounds of a shape of Qt 3D, computed when a program asks.
//
//  'QBoundingVolume::updateImplicitBounds' of Qt 6.12 always ends the
//  program where there is something to compute: what it computes from has to
//  say which volume it is for, and it never does. Here it does, and all else
//  is Qt's own. By two private headers of Qt, as decided on 2026-12-24.
//
//  Qt reads as many points as the program says there are, and never asks how
//  long the buffer is. That is looked at here first, as in cute_points.cpp
//  for a frame.
#include <QtCore/qbytearray.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qboundingvolume.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qgeometry.h>
#include <Qt3DCore/qgeometryview.h>
#include <Qt3DCore/private/calcboundingvolumejob_p.h>
#include <Qt3DCore/private/qboundingvolume_p.h>
#include <cstring>

//  Whether a geometry has given up its attributes; see cute_points.cpp.
bool cuteLacksPoints(const Qt3DCore::QGeometry *geometry);

namespace {

using Qt3DCore::QAttribute;

//  Whether so many bytes from a place on are inside of a buffer.
bool holds(const QByteArray &data, quint64 from, quint64 size) {
  const auto all = quint64(data.size());
  return from <= all && size <= all - from;
}

//  Whether each index is there, and each point it names. Reckoned as the
//  'BufferVisitor' of Qt does, in 32 bits.
template <typename Index>
bool holdsEach(const QByteArray &points, quint64 from, quint32 stride,
               const QByteArray &indexes, quint64 start, quint32 count,
               bool isRestarting, int restart) {
  if (!holds(indexes, start, quint64(count) * sizeof(Index)))
    return false;
  for (quint32 at = 0; at < count; ++at) {
    Index index;
    std::memcpy(&index, indexes.constData() + start + at * sizeof(Index),
                sizeof(Index));
    if (isRestarting && int(index) == restart)
      continue;
    const quint32 place = stride * quint32(index);
    if (!holds(points, from + quint64(place) * sizeof(float),
               3 * sizeof(float)))
      return false;
  }
  return true;
}

}  // namespace

//  Whether all that Qt reads of a geometry for its bounds is there.
bool cuteHoldsPoints(const QAttribute *position, const QAttribute *index,
                     int drawn, bool isRestarting, int restart) {
  const auto count = quint32(drawn);
  if (!count)
    return true;
  const QByteArray points = position->buffer()->data();
  const quint64 from = position->byteOffset();
  const quint32 bytes = position->byteStride();
  const quint32 stride = bytes ? bytes / quint32(sizeof(float)) : 3;
  if (!index) {
    //  In whole numbers and not in bytes, which may be too many to count.
    const quint64 last = quint64(count - 1) * stride;
    return holds(points, from, 0) &&
           last + 3 <= (quint64(points.size()) - from) / sizeof(float);
  }
  const QByteArray indexes = index->buffer()->data();
  const quint64 start = index->byteOffset();
  switch (index->vertexBaseType()) {
  case QAttribute::UnsignedByte:
    return holdsEach<quint8>(points, from, stride, indexes, start, count,
                             isRestarting, restart);
  case QAttribute::UnsignedShort:
    return holdsEach<quint16>(points, from, stride, indexes, start, count,
                              isRestarting, restart);
  case QAttribute::UnsignedInt:
    return holdsEach<quint32>(points, from, stride, indexes, start, count,
                              isRestarting, restart);
  default:
    return false;
  }
}

//  Computes the bounds: 1 where there are some, 0 where there is nothing to
//  compute them from, and -1 where a buffer is too short for it.
extern "C" Q_DECL_EXPORT
int ritual_cute_update_implicit_bounds(Qt3DCore::QBoundingVolume *self) {
  Qt3DCore::QGeometryView *view = self->view();
  if (!view || !view->geometry())
    return 0;
  if (view->isEnabled() && cuteLacksPoints(view->geometry()))
    return -1;
  auto data = Qt3DCore::BoundingVolumeComputeData::fromView(view);
  if (!data.valid())
    return 0;
  if (!cuteHoldsPoints(data.positionAttribute, data.indexAttribute,
                       data.vertexCount, view->primitiveRestartEnabled(),
                       view->restartIndexValue()))
    return -1;
  data.provider = self;
  const auto found = data.compute();
  if (!found.valid())
    return 0;
  Qt3DCore::QBoundingVolumePrivate::get(self)->setImplicitBounds(
      found.m_min, found.m_max, found.m_center, found.m_radius);
  return 1;
}
