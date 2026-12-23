//  Written by hand on 2026-12-22, whole: the rituals of the cute class
//  QMatrix2x2 (src/cutienator/QtGui/_q_matrix2x2.py), Qt's name for
//  QGenericMatrix<2, 2, float> of QtGui/qgenericmatrix.h, Qt 6.12.0.
//  RitualGenerator writes no ritual file for a class template, and
//  QMatrix2x2 is a specialization of one: each ritual here calls the
//  function of QGenericMatrix<2, 2, float> it names, as C++ calls it. Kept
//  as it is when RitualGenerator runs again; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtGui/qgenericmatrix.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>

//  QGenericMatrix<2, 2, float>::QGenericMatrix()
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_new() {
  return new QMatrix2x2();
}

//  QGenericMatrix<2, 2, float>::QGenericMatrix(Qt::Initialization)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_new_initialization(
    Qt::Initialization a0) {
  return new QMatrix2x2(a0);
}

//  QGenericMatrix<2, 2, float>::QGenericMatrix(const float *values):
//  Qt reads 4 numbers, row by row; Python hands over exactly 4.
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_new_values(const float *values) {
  return new QMatrix2x2(values);
}

//  QGenericMatrix<2, 2, float>::QGenericMatrix(const QGenericMatrix &)
//  (the copy constructor the compiler writes)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_copy(const QMatrix2x2 *other) {
  return new QMatrix2x2(*other);
}

//  QGenericMatrix<2, 2, float>::~QGenericMatrix() (the destructor the
//  compiler writes): Python removes its own QMatrix2x2 by it.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_delete(QMatrix2x2 *self) {
  delete self;
}

//  const float &QGenericMatrix<2, 2, float>::operator()(int row,
//      int column) const
//  Python checks row and column first: Qt only asserts them.
extern "C" Q_DECL_EXPORT
float ritual_cute_matrix2x2_at(
    const QMatrix2x2 *self,
    int row,
    int column) {
  return (*self)(row, column);
}

//  float &QGenericMatrix<2, 2, float>::operator()(int row, int column)
//  The element is written through the reference Qt gives, as C++
//  writes 'matrix(row, column) = value'.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_set_at(
    QMatrix2x2 *self,
    int row,
    int column,
    float value) {
  (*self)(row, column) = value;
}

//  bool QGenericMatrix<2, 2, float>::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix2x2_is_identity(const QMatrix2x2 *self) {
  return self->isIdentity();
}

//  void QGenericMatrix<2, 2, float>::setToIdentity()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_set_to_identity(QMatrix2x2 *self) {
  self->setToIdentity();
}

//  void QGenericMatrix<2, 2, float>::fill(float value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_fill(QMatrix2x2 *self, float value) {
  self->fill(value);
}

//  QGenericMatrix<2, 2, float> QGenericMatrix<2, 2, float>::transposed()
//      const
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_transposed(const QMatrix2x2 *self) {
  return new QMatrix2x2(self->transposed());
}

//  QGenericMatrix<2, 2, float> &QGenericMatrix<2, 2, float>::operator+=(
//      const QGenericMatrix<2, 2, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_add_assign(
    QMatrix2x2 *self,
    const QMatrix2x2 *other) {
  *self += *other;
}

//  QGenericMatrix<2, 2, float> &QGenericMatrix<2, 2, float>::operator-=(
//      const QGenericMatrix<2, 2, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_subtract_assign(
    QMatrix2x2 *self,
    const QMatrix2x2 *other) {
  *self -= *other;
}

//  QGenericMatrix<2, 2, float> &QGenericMatrix<2, 2, float>::operator*=(
//      float factor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_multiply_assign(
    QMatrix2x2 *self,
    float factor) {
  *self *= factor;
}

//  QGenericMatrix<2, 2, float> &QGenericMatrix<2, 2, float>::operator/=(
//      float divisor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_divide_assign(
    QMatrix2x2 *self,
    float divisor) {
  *self /= divisor;
}

//  bool QGenericMatrix<2, 2, float>::operator==(
//      const QGenericMatrix<2, 2, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix2x2_equal(
    const QMatrix2x2 *self,
    const QMatrix2x2 *other) {
  return *self == *other;
}

//  bool QGenericMatrix<2, 2, float>::operator!=(
//      const QGenericMatrix<2, 2, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix2x2_not_equal(
    const QMatrix2x2 *self,
    const QMatrix2x2 *other) {
  return *self != *other;
}

//  QGenericMatrix<2, 2, float> operator+(
//      const QGenericMatrix<2, 2, float> &m1,
//      const QGenericMatrix<2, 2, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_add(
    const QMatrix2x2 *m1,
    const QMatrix2x2 *m2) {
  return new QMatrix2x2(*m1 + *m2);
}

//  QGenericMatrix<2, 2, float> operator-(
//      const QGenericMatrix<2, 2, float> &m1,
//      const QGenericMatrix<2, 2, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_subtract(
    const QMatrix2x2 *m1,
    const QMatrix2x2 *m2) {
  return new QMatrix2x2(*m1 - *m2);
}

//  QGenericMatrix<2, 2, float> operator*(
//      const QGenericMatrix<2, 2, float> &m1,
//      const QGenericMatrix<2, 2, float> &m2)
//  (Qt's operator* of a N by M2 and a M1 by N matrix, with N, M1 and M2
//  all 2: the one product of two QMatrix2x2 that is a QMatrix2x2)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_multiply(
    const QMatrix2x2 *m1,
    const QMatrix2x2 *m2) {
  return new QMatrix2x2(*m1 * *m2);
}

//  QGenericMatrix<3, 2, float> operator*(
//      const QGenericMatrix<2, 2, float> &m1,
//      const QGenericMatrix<3, 2, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix2x2_times_matrix3x2(
    const QMatrix2x2 *m1,
    const QMatrix3x2 *m2) {
  return new QMatrix3x2(*m1 * *m2);
}

//  QGenericMatrix<4, 2, float> operator*(
//      const QGenericMatrix<2, 2, float> &m1,
//      const QGenericMatrix<4, 2, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix4x2 *ritual_cute_matrix2x2_times_matrix4x2(
    const QMatrix2x2 *m1,
    const QMatrix4x2 *m2) {
  return new QMatrix4x2(*m1 * *m2);
}

//  QGenericMatrix<2, 2, float> operator-(
//      const QGenericMatrix<2, 2, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_negate(const QMatrix2x2 *matrix) {
  return new QMatrix2x2(-*matrix);
}

//  QGenericMatrix<2, 2, float> operator*(float factor,
//      const QGenericMatrix<2, 2, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_factor_times(
    float factor,
    const QMatrix2x2 *matrix) {
  return new QMatrix2x2(factor * *matrix);
}

//  QGenericMatrix<2, 2, float> operator*(
//      const QGenericMatrix<2, 2, float> &matrix, float factor)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_times_factor(
    const QMatrix2x2 *matrix,
    float factor) {
  return new QMatrix2x2(*matrix * factor);
}

//  QGenericMatrix<2, 2, float> operator/(
//      const QGenericMatrix<2, 2, float> &matrix, float divisor)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_divide(
    const QMatrix2x2 *matrix,
    float divisor) {
  return new QMatrix2x2(*matrix / divisor);
}

//  void QGenericMatrix<2, 2, float>::copyDataTo(float *values) const
//  Python hands the address of room for 4 numbers, which Qt writes row
//  by row.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_copy_data_to(
    const QMatrix2x2 *self,
    float *values) {
  self->copyDataTo(values);
}

//  const float *QGenericMatrix<2, 2, float>::data() const
//  The 4 numbers as Qt keeps them, column by column; Python reads them
//  at once.
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix2x2_data(const QMatrix2x2 *self) {
  return self->data();
}

//  const float *QGenericMatrix<2, 2, float>::constData() const
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix2x2_const_data(const QMatrix2x2 *self) {
  return self->constData();
}

//  QList<QMatrix2x2>::QList()
extern "C" Q_DECL_EXPORT
QList<QMatrix2x2> *ritual_cute_matrix2x2_list_make() {
  return new QList<QMatrix2x2>();
}

//  void QList<QMatrix2x2>::append(const QMatrix2x2 &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_list_add(
    QList<QMatrix2x2> *self,
    const QMatrix2x2 *element) {
  self->append(*element);
}

//  qsizetype QList<QMatrix2x2>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_matrix2x2_list_size(const QList<QMatrix2x2> *self) {
  return self->size();
}

//  const QMatrix2x2 &QList<QMatrix2x2>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix2x2_list_at(
    const QList<QMatrix2x2> *self,
    long long index) {
  return new QMatrix2x2(self->at(index));
}

//  QList<QMatrix2x2>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix2x2_list_drop(QList<QMatrix2x2> *self) {
  delete self;
}

//  the QMetaType of QList<QMatrix2x2>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_matrix2x2_list_meta_type() {
  return new QMetaType(QMetaType::fromType<QList<QMatrix2x2>>());
}

//  the QMetaSequence of QList<QMatrix2x2>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_matrix2x2_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QMatrix2x2>>());
}
