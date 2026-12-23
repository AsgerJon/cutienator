//  Written by hand on 2026-12-22, whole: the rituals of the cute class
//  QMatrix4x3 (src/cutienator/QtGui/_q_matrix4x3.py), Qt's name for
//  QGenericMatrix<4, 3, float> of QtGui/qgenericmatrix.h, Qt 6.12.0.
//  RitualGenerator writes no ritual file for a class template, and
//  QMatrix4x3 is a specialization of one: each ritual here calls the
//  function of QGenericMatrix<4, 3, float> it names, as C++ calls it. Kept
//  as it is when RitualGenerator runs again; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtGui/qgenericmatrix.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>

//  QGenericMatrix<4, 3, float>::QGenericMatrix()
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_new() {
  return new QMatrix4x3();
}

//  QGenericMatrix<4, 3, float>::QGenericMatrix(Qt::Initialization)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_new_initialization(
    Qt::Initialization a0) {
  return new QMatrix4x3(a0);
}

//  QGenericMatrix<4, 3, float>::QGenericMatrix(const float *values):
//  Qt reads 12 numbers, row by row; Python hands over exactly 12.
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_new_values(const float *values) {
  return new QMatrix4x3(values);
}

//  QGenericMatrix<4, 3, float>::QGenericMatrix(const QGenericMatrix &)
//  (the copy constructor the compiler writes)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_copy(const QMatrix4x3 *other) {
  return new QMatrix4x3(*other);
}

//  QGenericMatrix<4, 3, float>::~QGenericMatrix() (the destructor the
//  compiler writes): Python removes its own QMatrix4x3 by it.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_delete(QMatrix4x3 *self) {
  delete self;
}

//  const float &QGenericMatrix<4, 3, float>::operator()(int row,
//      int column) const
//  Python checks row and column first: Qt only asserts them.
extern "C" Q_DECL_EXPORT
float ritual_cute_matrix4x3_at(
    const QMatrix4x3 *self,
    int row,
    int column) {
  return (*self)(row, column);
}

//  float &QGenericMatrix<4, 3, float>::operator()(int row, int column)
//  The element is written through the reference Qt gives, as C++
//  writes 'matrix(row, column) = value'.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_set_at(
    QMatrix4x3 *self,
    int row,
    int column,
    float value) {
  (*self)(row, column) = value;
}

//  bool QGenericMatrix<4, 3, float>::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix4x3_is_identity(const QMatrix4x3 *self) {
  return self->isIdentity();
}

//  void QGenericMatrix<4, 3, float>::setToIdentity()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_set_to_identity(QMatrix4x3 *self) {
  self->setToIdentity();
}

//  void QGenericMatrix<4, 3, float>::fill(float value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_fill(QMatrix4x3 *self, float value) {
  self->fill(value);
}

//  QGenericMatrix<3, 4, float> QGenericMatrix<4, 3, float>::transposed()
//      const
extern "C" Q_DECL_EXPORT
QMatrix3x4 *ritual_cute_matrix4x3_transposed(const QMatrix4x3 *self) {
  return new QMatrix3x4(self->transposed());
}

//  QGenericMatrix<4, 3, float> &QGenericMatrix<4, 3, float>::operator+=(
//      const QGenericMatrix<4, 3, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_add_assign(
    QMatrix4x3 *self,
    const QMatrix4x3 *other) {
  *self += *other;
}

//  QGenericMatrix<4, 3, float> &QGenericMatrix<4, 3, float>::operator-=(
//      const QGenericMatrix<4, 3, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_subtract_assign(
    QMatrix4x3 *self,
    const QMatrix4x3 *other) {
  *self -= *other;
}

//  QGenericMatrix<4, 3, float> &QGenericMatrix<4, 3, float>::operator*=(
//      float factor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_multiply_assign(
    QMatrix4x3 *self,
    float factor) {
  *self *= factor;
}

//  QGenericMatrix<4, 3, float> &QGenericMatrix<4, 3, float>::operator/=(
//      float divisor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_divide_assign(
    QMatrix4x3 *self,
    float divisor) {
  *self /= divisor;
}

//  bool QGenericMatrix<4, 3, float>::operator==(
//      const QGenericMatrix<4, 3, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix4x3_equal(
    const QMatrix4x3 *self,
    const QMatrix4x3 *other) {
  return *self == *other;
}

//  bool QGenericMatrix<4, 3, float>::operator!=(
//      const QGenericMatrix<4, 3, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix4x3_not_equal(
    const QMatrix4x3 *self,
    const QMatrix4x3 *other) {
  return *self != *other;
}

//  QGenericMatrix<4, 3, float> operator+(
//      const QGenericMatrix<4, 3, float> &m1,
//      const QGenericMatrix<4, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_add(
    const QMatrix4x3 *m1,
    const QMatrix4x3 *m2) {
  return new QMatrix4x3(*m1 + *m2);
}

//  QGenericMatrix<4, 3, float> operator-(
//      const QGenericMatrix<4, 3, float> &m1,
//      const QGenericMatrix<4, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_subtract(
    const QMatrix4x3 *m1,
    const QMatrix4x3 *m2) {
  return new QMatrix4x3(*m1 - *m2);
}

//  QGenericMatrix<2, 3, float> operator*(
//      const QGenericMatrix<4, 3, float> &m1,
//      const QGenericMatrix<2, 4, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix2x3 *ritual_cute_matrix4x3_times_matrix2x4(
    const QMatrix4x3 *m1,
    const QMatrix2x4 *m2) {
  return new QMatrix2x3(*m1 * *m2);
}

//  QGenericMatrix<3, 3, float> operator*(
//      const QGenericMatrix<4, 3, float> &m1,
//      const QGenericMatrix<3, 4, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x3 *ritual_cute_matrix4x3_times_matrix3x4(
    const QMatrix4x3 *m1,
    const QMatrix3x4 *m2) {
  return new QMatrix3x3(*m1 * *m2);
}

//  QGenericMatrix<4, 3, float> operator-(
//      const QGenericMatrix<4, 3, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_negate(const QMatrix4x3 *matrix) {
  return new QMatrix4x3(-*matrix);
}

//  QGenericMatrix<4, 3, float> operator*(float factor,
//      const QGenericMatrix<4, 3, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_factor_times(
    float factor,
    const QMatrix4x3 *matrix) {
  return new QMatrix4x3(factor * *matrix);
}

//  QGenericMatrix<4, 3, float> operator*(
//      const QGenericMatrix<4, 3, float> &matrix, float factor)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_times_factor(
    const QMatrix4x3 *matrix,
    float factor) {
  return new QMatrix4x3(*matrix * factor);
}

//  QGenericMatrix<4, 3, float> operator/(
//      const QGenericMatrix<4, 3, float> &matrix, float divisor)
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_divide(
    const QMatrix4x3 *matrix,
    float divisor) {
  return new QMatrix4x3(*matrix / divisor);
}

//  void QGenericMatrix<4, 3, float>::copyDataTo(float *values) const
//  Python hands the address of room for 12 numbers, which Qt writes row
//  by row.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_copy_data_to(
    const QMatrix4x3 *self,
    float *values) {
  self->copyDataTo(values);
}

//  const float *QGenericMatrix<4, 3, float>::data() const
//  The 12 numbers as Qt keeps them, column by column; Python reads them
//  at once.
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix4x3_data(const QMatrix4x3 *self) {
  return self->data();
}

//  const float *QGenericMatrix<4, 3, float>::constData() const
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix4x3_const_data(const QMatrix4x3 *self) {
  return self->constData();
}

//  QList<QMatrix4x3>::QList()
extern "C" Q_DECL_EXPORT
QList<QMatrix4x3> *ritual_cute_matrix4x3_list_make() {
  return new QList<QMatrix4x3>();
}

//  void QList<QMatrix4x3>::append(const QMatrix4x3 &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_list_add(
    QList<QMatrix4x3> *self,
    const QMatrix4x3 *element) {
  self->append(*element);
}

//  qsizetype QList<QMatrix4x3>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_matrix4x3_list_size(const QList<QMatrix4x3> *self) {
  return self->size();
}

//  const QMatrix4x3 &QList<QMatrix4x3>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMatrix4x3 *ritual_cute_matrix4x3_list_at(
    const QList<QMatrix4x3> *self,
    long long index) {
  return new QMatrix4x3(self->at(index));
}

//  QList<QMatrix4x3>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix4x3_list_drop(QList<QMatrix4x3> *self) {
  delete self;
}

//  the QMetaType of QList<QMatrix4x3>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_matrix4x3_list_meta_type() {
  return new QMetaType(QMetaType::fromType<QList<QMatrix4x3>>());
}

//  the QMetaSequence of QList<QMatrix4x3>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_matrix4x3_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QMatrix4x3>>());
}
