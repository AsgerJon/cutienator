//  Written by hand on 2026-12-22, whole: the rituals of the cute class
//  QMatrix3x2 (src/cutienator/QtGui/_q_matrix3x2.py), Qt's name for
//  QGenericMatrix<3, 2, float> of QtGui/qgenericmatrix.h, Qt 6.12.0.
//  RitualGenerator writes no ritual file for a class template, and
//  QMatrix3x2 is a specialization of one: each ritual here calls the
//  function of QGenericMatrix<3, 2, float> it names, as C++ calls it. Kept
//  as it is when RitualGenerator runs again; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtGui/qgenericmatrix.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>

//  QGenericMatrix<3, 2, float>::QGenericMatrix()
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_new() {
  return new QMatrix3x2();
}

//  QGenericMatrix<3, 2, float>::QGenericMatrix(Qt::Initialization)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_new_initialization(
    Qt::Initialization a0) {
  return new QMatrix3x2(a0);
}

//  QGenericMatrix<3, 2, float>::QGenericMatrix(const float *values):
//  Qt reads 6 numbers, row by row; Python hands over exactly 6.
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_new_values(const float *values) {
  return new QMatrix3x2(values);
}

//  QGenericMatrix<3, 2, float>::QGenericMatrix(const QGenericMatrix &)
//  (the copy constructor the compiler writes)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_copy(const QMatrix3x2 *other) {
  return new QMatrix3x2(*other);
}

//  QGenericMatrix<3, 2, float>::~QGenericMatrix() (the destructor the
//  compiler writes): Python removes its own QMatrix3x2 by it.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_delete(QMatrix3x2 *self) {
  delete self;
}

//  const float &QGenericMatrix<3, 2, float>::operator()(int row,
//      int column) const
//  Python checks row and column first: Qt only asserts them.
extern "C" Q_DECL_EXPORT
float ritual_cute_matrix3x2_at(
    const QMatrix3x2 *self,
    int row,
    int column) {
  return (*self)(row, column);
}

//  float &QGenericMatrix<3, 2, float>::operator()(int row, int column)
//  The element is written through the reference Qt gives, as C++
//  writes 'matrix(row, column) = value'.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_set_at(
    QMatrix3x2 *self,
    int row,
    int column,
    float value) {
  (*self)(row, column) = value;
}

//  bool QGenericMatrix<3, 2, float>::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix3x2_is_identity(const QMatrix3x2 *self) {
  return self->isIdentity();
}

//  void QGenericMatrix<3, 2, float>::setToIdentity()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_set_to_identity(QMatrix3x2 *self) {
  self->setToIdentity();
}

//  void QGenericMatrix<3, 2, float>::fill(float value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_fill(QMatrix3x2 *self, float value) {
  self->fill(value);
}

//  QGenericMatrix<2, 3, float> QGenericMatrix<3, 2, float>::transposed()
//      const
extern "C" Q_DECL_EXPORT
QMatrix2x3 *ritual_cute_matrix3x2_transposed(const QMatrix3x2 *self) {
  return new QMatrix2x3(self->transposed());
}

//  QGenericMatrix<3, 2, float> &QGenericMatrix<3, 2, float>::operator+=(
//      const QGenericMatrix<3, 2, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_add_assign(
    QMatrix3x2 *self,
    const QMatrix3x2 *other) {
  *self += *other;
}

//  QGenericMatrix<3, 2, float> &QGenericMatrix<3, 2, float>::operator-=(
//      const QGenericMatrix<3, 2, float> &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_subtract_assign(
    QMatrix3x2 *self,
    const QMatrix3x2 *other) {
  *self -= *other;
}

//  QGenericMatrix<3, 2, float> &QGenericMatrix<3, 2, float>::operator*=(
//      float factor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_multiply_assign(
    QMatrix3x2 *self,
    float factor) {
  *self *= factor;
}

//  QGenericMatrix<3, 2, float> &QGenericMatrix<3, 2, float>::operator/=(
//      float divisor)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_divide_assign(
    QMatrix3x2 *self,
    float divisor) {
  *self /= divisor;
}

//  bool QGenericMatrix<3, 2, float>::operator==(
//      const QGenericMatrix<3, 2, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix3x2_equal(
    const QMatrix3x2 *self,
    const QMatrix3x2 *other) {
  return *self == *other;
}

//  bool QGenericMatrix<3, 2, float>::operator!=(
//      const QGenericMatrix<3, 2, float> &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_matrix3x2_not_equal(
    const QMatrix3x2 *self,
    const QMatrix3x2 *other) {
  return *self != *other;
}

//  QGenericMatrix<3, 2, float> operator+(
//      const QGenericMatrix<3, 2, float> &m1,
//      const QGenericMatrix<3, 2, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_add(
    const QMatrix3x2 *m1,
    const QMatrix3x2 *m2) {
  return new QMatrix3x2(*m1 + *m2);
}

//  QGenericMatrix<3, 2, float> operator-(
//      const QGenericMatrix<3, 2, float> &m1,
//      const QGenericMatrix<3, 2, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_subtract(
    const QMatrix3x2 *m1,
    const QMatrix3x2 *m2) {
  return new QMatrix3x2(*m1 - *m2);
}

//  QGenericMatrix<2, 2, float> operator*(
//      const QGenericMatrix<3, 2, float> &m1,
//      const QGenericMatrix<2, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix2x2 *ritual_cute_matrix3x2_times_matrix2x3(
    const QMatrix3x2 *m1,
    const QMatrix2x3 *m2) {
  return new QMatrix2x2(*m1 * *m2);
}

//  QGenericMatrix<3, 2, float> operator*(
//      const QGenericMatrix<3, 2, float> &m1,
//      const QGenericMatrix<3, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_times_matrix3x3(
    const QMatrix3x2 *m1,
    const QMatrix3x3 *m2) {
  return new QMatrix3x2(*m1 * *m2);
}

//  QGenericMatrix<4, 2, float> operator*(
//      const QGenericMatrix<3, 2, float> &m1,
//      const QGenericMatrix<4, 3, float> &m2)
extern "C" Q_DECL_EXPORT
QMatrix4x2 *ritual_cute_matrix3x2_times_matrix4x3(
    const QMatrix3x2 *m1,
    const QMatrix4x3 *m2) {
  return new QMatrix4x2(*m1 * *m2);
}

//  QGenericMatrix<3, 2, float> operator-(
//      const QGenericMatrix<3, 2, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_negate(const QMatrix3x2 *matrix) {
  return new QMatrix3x2(-*matrix);
}

//  QGenericMatrix<3, 2, float> operator*(float factor,
//      const QGenericMatrix<3, 2, float> &matrix)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_factor_times(
    float factor,
    const QMatrix3x2 *matrix) {
  return new QMatrix3x2(factor * *matrix);
}

//  QGenericMatrix<3, 2, float> operator*(
//      const QGenericMatrix<3, 2, float> &matrix, float factor)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_times_factor(
    const QMatrix3x2 *matrix,
    float factor) {
  return new QMatrix3x2(*matrix * factor);
}

//  QGenericMatrix<3, 2, float> operator/(
//      const QGenericMatrix<3, 2, float> &matrix, float divisor)
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_divide(
    const QMatrix3x2 *matrix,
    float divisor) {
  return new QMatrix3x2(*matrix / divisor);
}

//  void QGenericMatrix<3, 2, float>::copyDataTo(float *values) const
//  Python hands the address of room for 6 numbers, which Qt writes row
//  by row.
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_copy_data_to(
    const QMatrix3x2 *self,
    float *values) {
  self->copyDataTo(values);
}

//  const float *QGenericMatrix<3, 2, float>::data() const
//  The 6 numbers as Qt keeps them, column by column; Python reads them
//  at once.
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix3x2_data(const QMatrix3x2 *self) {
  return self->data();
}

//  const float *QGenericMatrix<3, 2, float>::constData() const
extern "C" Q_DECL_EXPORT
const float *ritual_cute_matrix3x2_const_data(const QMatrix3x2 *self) {
  return self->constData();
}

//  QList<QMatrix3x2>::QList()
extern "C" Q_DECL_EXPORT
QList<QMatrix3x2> *ritual_cute_matrix3x2_list_make() {
  return new QList<QMatrix3x2>();
}

//  void QList<QMatrix3x2>::append(const QMatrix3x2 &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_list_add(
    QList<QMatrix3x2> *self,
    const QMatrix3x2 *element) {
  self->append(*element);
}

//  qsizetype QList<QMatrix3x2>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_matrix3x2_list_size(const QList<QMatrix3x2> *self) {
  return self->size();
}

//  const QMatrix3x2 &QList<QMatrix3x2>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMatrix3x2 *ritual_cute_matrix3x2_list_at(
    const QList<QMatrix3x2> *self,
    long long index) {
  return new QMatrix3x2(self->at(index));
}

//  QList<QMatrix3x2>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_matrix3x2_list_drop(QList<QMatrix3x2> *self) {
  delete self;
}

//  the QMetaType of QList<QMatrix3x2>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_matrix3x2_list_meta_type() {
  return new QMetaType(QMetaType::fromType<QList<QMatrix3x2>>());
}

//  the QMetaSequence of QList<QMatrix3x2>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_matrix3x2_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QMatrix3x2>>());
}
