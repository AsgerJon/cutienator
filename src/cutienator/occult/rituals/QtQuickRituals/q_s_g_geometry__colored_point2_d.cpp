//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsggeometry.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>

//  void QSGGeometry::ColoredPoint2D::set(float nx, float ny, uchar nr, uchar
//      ng, uchar nb, uchar na)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry14ColoredPoint2D3setEffhhhh(
    QSGGeometry::ColoredPoint2D *self,
    float nx,
    float ny,
    uchar nr,
    uchar ng,
    uchar nb,
    uchar na) {
  self->set(nx, ny, nr, ng, nb, na);
}

//  QSGGeometry::ColoredPoint2D::~ColoredPoint2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSGGeometry14ColoredPoint2DD1Ev(
    QSGGeometry::ColoredPoint2D *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSGGeometry::ColoredPoint2D::ColoredPoint2D()
extern "C" Q_DECL_EXPORT
QSGGeometry::ColoredPoint2D *ritual_ZN11QSGGeometry14ColoredPoint2DC1Ev() {
  return new QSGGeometry::ColoredPoint2D();
}

//  QSGGeometry::ColoredPoint2D::ColoredPoint2D(const
//      QSGGeometry::ColoredPoint2D &other)
extern "C" Q_DECL_EXPORT
QSGGeometry::ColoredPoint2D *ritual_ZN11QSGGeometry14ColoredPoint2DC1ERKS0_(
    const QSGGeometry::ColoredPoint2D *other) {
  return new QSGGeometry::ColoredPoint2D(*other);
}

//  reads the data member float QSGGeometry::ColoredPoint2D::x
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry14ColoredPoint2D1x(
    QSGGeometry::ColoredPoint2D *self) {
  return self->x;
}

//  writes the data member float QSGGeometry::ColoredPoint2D::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14ColoredPoint2D1x(
    QSGGeometry::ColoredPoint2D *self,
    float value) {
  self->x = value;
}

//  reads the data member float QSGGeometry::ColoredPoint2D::y
extern "C" Q_DECL_EXPORT
float ritual_get_11QSGGeometry14ColoredPoint2D1y(
    QSGGeometry::ColoredPoint2D *self) {
  return self->y;
}

//  writes the data member float QSGGeometry::ColoredPoint2D::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14ColoredPoint2D1y(
    QSGGeometry::ColoredPoint2D *self,
    float value) {
  self->y = value;
}

//  reads the data member unsigned char QSGGeometry::ColoredPoint2D::r
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_11QSGGeometry14ColoredPoint2D1r(
    QSGGeometry::ColoredPoint2D *self) {
  return self->r;
}

//  writes the data member unsigned char QSGGeometry::ColoredPoint2D::r
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14ColoredPoint2D1r(
    QSGGeometry::ColoredPoint2D *self,
    unsigned char value) {
  self->r = value;
}

//  reads the data member unsigned char QSGGeometry::ColoredPoint2D::g
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_11QSGGeometry14ColoredPoint2D1g(
    QSGGeometry::ColoredPoint2D *self) {
  return self->g;
}

//  writes the data member unsigned char QSGGeometry::ColoredPoint2D::g
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14ColoredPoint2D1g(
    QSGGeometry::ColoredPoint2D *self,
    unsigned char value) {
  self->g = value;
}

//  reads the data member unsigned char QSGGeometry::ColoredPoint2D::b
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_11QSGGeometry14ColoredPoint2D1b(
    QSGGeometry::ColoredPoint2D *self) {
  return self->b;
}

//  writes the data member unsigned char QSGGeometry::ColoredPoint2D::b
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14ColoredPoint2D1b(
    QSGGeometry::ColoredPoint2D *self,
    unsigned char value) {
  self->b = value;
}

//  reads the data member unsigned char QSGGeometry::ColoredPoint2D::a
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_11QSGGeometry14ColoredPoint2D1a(
    QSGGeometry::ColoredPoint2D *self) {
  return self->a;
}

//  writes the data member unsigned char QSGGeometry::ColoredPoint2D::a
extern "C" Q_DECL_EXPORT
void ritual_set_11QSGGeometry14ColoredPoint2D1a(
    QSGGeometry::ColoredPoint2D *self,
    unsigned char value) {
  self->a = value;
}

//  QList<QSGGeometry::ColoredPoint2D>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGGeometry::ColoredPoint2D> *ritual_list_make_QSGGeometry__ColoredPoint2D() {
  return new QList<QSGGeometry::ColoredPoint2D>();
}

//  void QList<QSGGeometry::ColoredPoint2D>::append(const
//      QSGGeometry::ColoredPoint2D &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGGeometry__ColoredPoint2D(
    QList<QSGGeometry::ColoredPoint2D> *self,
    const QSGGeometry::ColoredPoint2D *element) {
  self->append(*element);
}

//  qsizetype QList<QSGGeometry::ColoredPoint2D>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGGeometry__ColoredPoint2D(
    const QList<QSGGeometry::ColoredPoint2D> *self) {
  return self->size();
}

//  const QSGGeometry::ColoredPoint2D
//      &QList<QSGGeometry::ColoredPoint2D>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGGeometry::ColoredPoint2D *ritual_list_at_QSGGeometry__ColoredPoint2D(
    const QList<QSGGeometry::ColoredPoint2D> *self,
    long long index) {
  return new QSGGeometry::ColoredPoint2D(self->at(index));
}

//  QList<QSGGeometry::ColoredPoint2D>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGGeometry__ColoredPoint2D(
    QList<QSGGeometry::ColoredPoint2D> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGeometry::ColoredPoint2D, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGeometry_ColoredPoint2D() {
  return new QMetaType(QMetaType::fromType<QSGGeometry::ColoredPoint2D>());
}

//  the QMetaType of QList<QSGGeometry::ColoredPoint2D>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGGeometry__ColoredPoint2D() {
  return new QMetaType(QMetaType::fromType<QList<QSGGeometry::ColoredPoint2D>>());
}

//  the QMetaSequence of QList<QSGGeometry::ColoredPoint2D>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGGeometry__ColoredPoint2D() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGGeometry::ColoredPoint2D>>());
}
