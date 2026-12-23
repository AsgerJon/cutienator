//  Written by hand on 2026-12-07, whole, and on 2026-12-22 the products with
//  a matrix of another size and the list: the rituals of the cute class
//  QMatrix3x3 (src/cutienator/QtGui/_q_matrix3x3.py), Qt's name for
//  QGenericMatrix<3, 3, float> of QtGui/qgenericmatrix.h, Qt 6.12.0.
//  RitualGenerator writes no ritual file for a class template, and
//  QMatrix3x3 is a specialization of one: each ritual here calls the
//  function of QGenericMatrix<3, 3, float> it names, as C++ calls it.
//  Kept as it is when RitualGenerator runs again; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtGui/qgenericmatrix.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>

//  QGenericMatrix<3, 3, float>::QGenericMatrix()
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_new() {
  return new QMatrix3x3();
}

//  QGenericMatrix<3, 3, float>::QGenericMatrix(Qt::Initialization)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_new_initialization(
    Qt::Initialization a0) {
  return new QMatrix3x3(a0);
}

//  QGenericMatrix<3, 3, float>::QGenericMatrix(const float *values):
//  Qt reads 9 numbers, row by row; Python hands over exactly 9.
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_new_values(const float *values) {
  return new QMatrix3x3(values);
}

//  QGenericMatrix<3, 3, float>::QGenericMatrix(const QGenericMatrix &)
//  (the copy constructor the compiler writes)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_copy(const QMatrix3x3 *other) {
  return new QMatrix3x3(*other);
}

//  QGenericMatrix<3, 3, float>::~QGenericMatrix() (the destructor the
//  compiler writes): Python removes its own QMatrix3x3 by it.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_delete(QMatrix3x3 *self) {
  delete self;
}

//  const float &QGenericMatrix<3, 3, float>::operator()(int row,
//      int column) const
//  Python checks row and column first: Qt only asserts them.
extern "C" Q_DECL_EXPORT
float ritual_cute_matrix3x3_at(
    const QMatrix3x3 *self,
    int row,
    int column) {
  return (*self)(row, column);
}

//  float &QGenericMatrix<3, 3, float>::operator()(int row, int column)
//  The element is written through the reference Qt gives, as C++
//  writes 'matrix(row, column) = value'.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_set_at(
    QMatrix3x3 *self,
    int row,
    int column,
    float value) {
  (*self)(row, column) = value;
}

//  bool QGenericMatrix<3, 3, float>::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix3x3_is_identity(const QMatrix3x3 *self) {
  return self->isIdentity();
}

//  void QGenericMatrix<3, 3, float>::setToIdentity()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_set_to_identity(QMatrix3x3 *self) {
  self->setToIdentity();
}

//  void QGenericMatrix<3, 3, float>::fill(float value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_fill(QMatrix3x3 *self, float value) {
  self->fill(value);
}

//  QGenericMatrix<3, 3, float> QGenericMatrix<3, 3, float>::transposed()
//      const
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_transposed(const QMatrix3x3 *self) {
  return new QMatrix3x3(self->transposed());
}

//  QGenericMatrix<3, 3, float> &QGenericMatrix<3, 3, float>::operator+=(
//      const QGenericMatrix<3, 3, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_add_assign(
    QMatrix3x3 *self,
    const QMatrix3x3 *other) {
  *self += *other;
}

//  QGenericMatrix<3, 3, float> &QGenericMatrix<3, 3, float>::operator-=(
//      const QGenericMatrix<3, 3, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_subtract_assign(
    QMatrix3x3 *self,
    const QMatrix3x3 *other) {
  *self -= *other;
}

//  QGenericMatrix<3, 3, float> &QGenericMatrix<3, 3, float>::operator*=(
//      float factor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_multiply_assign(
    QMatrix3x3 *self,
    float factor) {
  *self *= factor;
}

//  QGenericMatrix<3, 3, float> &QGenericMatrix<3, 3, float>::operator/=(
//      float divisor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_divide_assign(
    QMatrix3x3 *self,
    float divisor) {
  *self /= divisor;
}

//  bool QGenericMatrix<3, 3, float>::operator==(
//      const QGenericMatrix<3, 3, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix3x3_equal(
    const QMatrix3x3 *self,
    const QMatrix3x3 *other) {
  return *self == *other;
}

//  bool QGenericMatrix<3, 3, float>::operator!=(
//      const QGenericMatrix<3, 3, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix3x3_not_equal(
    const QMatrix3x3 *self,
    const QMatrix3x3 *other) {
  return *self != *other;
}

//  QGenericMatrix<3, 3, float> operator+(
//      const QGenericMatrix<3, 3, float> &m1,
//      const QGenericMatrix<3, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_add(
    const QMatrix3x3 *m1,
    const QMatrix3x3 *m2) {
  return new QMatrix3x3(*m1 + *m2);
}

//  QGenericMatrix<3, 3, float> operator-(
//      const QGenericMatrix<3, 3, float> &m1,
//      const QGenericMatrix<3, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_subtract(
    const QMatrix3x3 *m1,
    const QMatrix3x3 *m2) {
  return new QMatrix3x3(*m1 - *m2);
}

//  QGenericMatrix<3, 3, float> operator*(
//      const QGenericMatrix<3, 3, float> &m1,
//      const QGenericMatrix<3, 3, float> &m2)
//  (Qt's operator* of a N by M2 and a M1 by N matrix, with N, M1 and M2
//  all 3: the one product of two QMatrix3x3 that is a QMatrix3x3)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_multiply(
    const QMatrix3x3 *m1,
    const QMatrix3x3 *m2) {
  return new QMatrix3x3(*m1 * *m2);
}

//  QGenericMatrix<2, 3, float> operator*(
//      const QGenericMatrix<3, 3, float> &m1,
//      const QGenericMatrix<2, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix2x3 *ritual_cute_matrix3x3_times_matrix2x3(
    const QMatrix3x3 *m1,
    const QMatrix2x3 *m2) {
  return new QMatrix2x3(*m1 * *m2);
}

//  QGenericMatrix<4, 3, float> operator*(
//      const QGenericMatrix<3, 3, float> &m1,
//      const QGenericMatrix<4, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix3x3_times_matrix4x3(
    const QMatrix3x3 *m1,
    const QMatrix4x3 *m2) {
  return new QMatrix4x3(*m1 * *m2);
}

//  QGenericMatrix<3, 3, float> operator-(
//      const QGenericMatrix<3, 3, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_negate(const QMatrix3x3 *matrix) {
  return new QMatrix3x3(-*matrix);
}

//  QGenericMatrix<3, 3, float> operator*(float factor,
//      const QGenericMatrix<3, 3, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_factor_times(
    float factor,
    const QMatrix3x3 *matrix) {
  return new QMatrix3x3(factor * *matrix);
}

//  QGenericMatrix<3, 3, float> operator*(
//      const QGenericMatrix<3, 3, float> &matrix, float factor)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_times_factor(
    const QMatrix3x3 *matrix,
    float factor) {
  return new QMatrix3x3(*matrix * factor);
}

//  QGenericMatrix<3, 3, float> operator/(
//      const QGenericMatrix<3, 3, float> &matrix, float divisor)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_divide(
    const QMatrix3x3 *matrix,
    float divisor) {
  return new QMatrix3x3(*matrix / divisor);
}

//  void QGenericMatrix<3, 3, float>::copyDataTo(float *values) const
//  Python hands the address of room for 9 numbers, which Qt writes row
//  by row.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_copy_data_to(
    const QMatrix3x3 *self,
    float *values) {
  self->copyDataTo(values);
}

//  const float *QGenericMatrix<3, 3, float>::data() const
//  The 9 numbers as Qt keeps them, column by column; Python reads them
//  at once.
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix3x3_data(const QMatrix3x3 *self) {
  return self->data();
}

//  const float *QGenericMatrix<3, 3, float>::constData() const
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix3x3_const_data(const QMatrix3x3 *self) {
  return self->constData();
}

//  QList<QMatrix3x3>::QList()
extern "C" Q_DECL_EXPORT
QList<QMatrix3x3> *ritual_cute_matrix3x3_list_make() {
  return new QList<QMatrix3x3>();
}

//  void QList<QMatrix3x3>::append(const QMatrix3x3 &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_list_add(
    QList<QMatrix3x3> *self,
    const QMatrix3x3 *element) {
  self->append(*element);
}

//  qsizetype QList<QMatrix3x3>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_matrix3x3_list_size(const QList<QMatrix3x3> *self) {
  return self->size();
}

//  const QMatrix3x3 &QList<QMatrix3x3>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix3x3_list_at(
    const QList<QMatrix3x3> *self,
    long long index) {
  return new QMatrix3x3(self->at(index));
}

//  QList<QMatrix3x3>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x3_list_drop(QList<QMatrix3x3> *self) {
  delete self;
}

//  the QMetaType of QList<QMatrix3x3>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_matrix3x3_list_meta_type() {
  return new QMetaType(QMetaType::fromType<QList<QMatrix3x3>>());
}

//  the QMetaSequence of QList<QMatrix3x3>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_matrix3x3_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QMatrix3x3>>());
}
