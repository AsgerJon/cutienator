//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotilespec_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QGeoTileSpec::QGeoTileSpec()
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZN12QGeoTileSpecC1Ev() {
  return new QGeoTileSpec();
}

//  QGeoTileSpec::QGeoTileSpec(const QGeoTileSpec &other)
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZN12QGeoTileSpecC1ERKS_(const QGeoTileSpec *other) {
  return new QGeoTileSpec(*other);
}

//  QGeoTileSpec::QGeoTileSpec(QGeoTileSpec &&other)
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZN12QGeoTileSpecC1EOS_(QGeoTileSpec *other) {
  return new QGeoTileSpec(std::move(*other));
}

//  QGeoTileSpec::QGeoTileSpec(const QString &plugin, int mapId, int zoom,
//      int x, int y, int version)
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZN12QGeoTileSpecC1ERK7QStringiiiii(
    const QString *plugin,
    int mapId,
    int zoom,
    int x,
    int y,
    int version) {
  return new QGeoTileSpec(*plugin, mapId, zoom, x, y, version);
}

//  QGeoTileSpec::~QGeoTileSpec()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpecD1Ev(QGeoTileSpec *self) {
  delete self;
}

//  QGeoTileSpec &QGeoTileSpec::operator=(const QGeoTileSpec &other)
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZN12QGeoTileSpecaSERKS_(
    QGeoTileSpec *self,
    const QGeoTileSpec *other) {
  return &(self->operator=(*other));
}

//  QGeoTileSpec &QGeoTileSpec::operator=(QGeoTileSpec &&other)
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZN12QGeoTileSpecaSEOS_(
    QGeoTileSpec *self,
    QGeoTileSpec *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGeoTileSpec::swap(QGeoTileSpec &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpec4swapERS_(
    QGeoTileSpec *self,
    QGeoTileSpec *other) {
  self->swap(*other);
}

//  QString QGeoTileSpec::plugin() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QGeoTileSpec6pluginEv(const QGeoTileSpec *self) {
  return new QString(self->plugin());
}

//  void QGeoTileSpec::setZoom(int zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpec7setZoomEi(QGeoTileSpec *self, int zoom) {
  self->setZoom(zoom);
}

//  int QGeoTileSpec::zoom() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QGeoTileSpec4zoomEv(const QGeoTileSpec *self) {
  return self->zoom();
}

//  void QGeoTileSpec::setX(int x)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpec4setXEi(QGeoTileSpec *self, int x) {
  self->setX(x);
}

//  int QGeoTileSpec::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QGeoTileSpec1xEv(const QGeoTileSpec *self) {
  return self->x();
}

//  void QGeoTileSpec::setY(int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpec4setYEi(QGeoTileSpec *self, int y) {
  self->setY(y);
}

//  int QGeoTileSpec::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QGeoTileSpec1yEv(const QGeoTileSpec *self) {
  return self->y();
}

//  void QGeoTileSpec::setMapId(int mapId)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpec8setMapIdEi(QGeoTileSpec *self, int mapId) {
  self->setMapId(mapId);
}

//  int QGeoTileSpec::mapId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QGeoTileSpec5mapIdEv(const QGeoTileSpec *self) {
  return self->mapId();
}

//  void QGeoTileSpec::setVersion(int version)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGeoTileSpec10setVersionEi(QGeoTileSpec *self, int version) {
  self->setVersion(version);
}

//  int QGeoTileSpec::version() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QGeoTileSpec7versionEv(const QGeoTileSpec *self) {
  return self->version();
}

//  bool operator==(const QGeoTileSpec &lhs, const QGeoTileSpec &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QGeoTileSpecS1_(
    const QGeoTileSpec *lhs,
    const QGeoTileSpec *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoTileSpec &lhs, const QGeoTileSpec &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QGeoTileSpecS1_(
    const QGeoTileSpec *lhs,
    const QGeoTileSpec *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const QGeoTileSpec &lhs, const QGeoTileSpec &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK12QGeoTileSpecS1_(
    const QGeoTileSpec *lhs,
    const QGeoTileSpec *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool QGeoTileSpec::isEqual(const QGeoTileSpec &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QGeoTileSpec7isEqualERKS_(
    const QGeoTileSpec *self,
    const QGeoTileSpec *rhs) {
  return self->isEqual(*rhs);
}

//  bool QGeoTileSpec::isLess(const QGeoTileSpec &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QGeoTileSpec6isLessERKS_(
    const QGeoTileSpec *self,
    const QGeoTileSpec *rhs) {
  return self->isLess(*rhs);
}

//  size_t QGeoTileSpec::hash(size_t seed) const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK12QGeoTileSpec4hashEm(
    const QGeoTileSpec *self,
    size_t seed) {
  return self->hash(seed);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QGeoTileSpec>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoTileSpec> *ritual_list_make_QGeoTileSpec() {
  return new QList<QGeoTileSpec>();
}

//  void QList<QGeoTileSpec>::append(const QGeoTileSpec &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGeoTileSpec(
    QList<QGeoTileSpec> *self,
    const QGeoTileSpec *element) {
  self->append(*element);
}

//  qsizetype QList<QGeoTileSpec>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGeoTileSpec(const QList<QGeoTileSpec> *self) {
  return self->size();
}

//  const QGeoTileSpec &QList<QGeoTileSpec>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_list_at_QGeoTileSpec(
    const QList<QGeoTileSpec> *self,
    long long index) {
  return new QGeoTileSpec(self->at(index));
}

//  QList<QGeoTileSpec>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGeoTileSpec(QList<QGeoTileSpec> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QGeoTileSpec>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QGeoTileSpec> *ritual_qset_make_QGeoTileSpec() {
  return new QSet<QGeoTileSpec>();
}

//  void QSet<QGeoTileSpec>::insert(const QGeoTileSpec &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QGeoTileSpec(
    QSet<QGeoTileSpec> *self,
    const QGeoTileSpec *element) {
  self->insert(*element);
}

//  qsizetype QSet<QGeoTileSpec>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QGeoTileSpec(const QSet<QGeoTileSpec> *self) {
  return self->size();
}

//  const QGeoTileSpec &QSet<QGeoTileSpec>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_qset_at_QGeoTileSpec(
    const QSet<QGeoTileSpec> *self,
    long long index) {
  return new QGeoTileSpec(*std::next(self->cbegin(), index));
}

//  QSet<QGeoTileSpec>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QGeoTileSpec(QSet<QGeoTileSpec> *self) {
  delete self;
}
