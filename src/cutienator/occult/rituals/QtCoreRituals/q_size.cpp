//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsize.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  rituals for functions the generator leaves out: 2. Kept as it is when the
//  generator runs again.
#include <QtCore/qsize.h>
#include <QtCore/qmargins.h>
#include <QtCore/qlist.h>
#include <QtCore/QSize>

//  QSize::QSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1Ev() {
  return new QSize();
}

//  QSize::QSize(int w, int h)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1Eii(int w, int h) {
  return new QSize(w, h);
}

//  bool QSize::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSize6isNullEv(const QSize *self) {
  return self->isNull();
}

//  bool QSize::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSize7isEmptyEv(const QSize *self) {
  return self->isEmpty();
}

//  bool QSize::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSize7isValidEv(const QSize *self) {
  return self->isValid();
}

//  int QSize::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QSize5widthEv(const QSize *self) {
  return self->width();
}

//  int QSize::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QSize6heightEv(const QSize *self) {
  return self->height();
}

//  void QSize::setWidth(int w)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize8setWidthEi(QSize *self, int w) {
  self->setWidth(w);
}

//  void QSize::setHeight(int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize9setHeightEi(QSize *self, int h) {
  self->setHeight(h);
}

//  void QSize::transpose()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize9transposeEv(QSize *self) {
  self->transpose();
}

//  QSize QSize::transposed() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize10transposedEv(const QSize *self) {
  return new QSize(self->transposed());
}

//  void QSize::scale(int w, int h, Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize5scaleEiiN2Qt15AspectRatioModeE(
    QSize *self,
    int w,
    int h,
    Qt::AspectRatioMode mode) {
  self->scale(w, h, mode);
}

//  void QSize::scale(const QSize &s, Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize5scaleERKS_N2Qt15AspectRatioModeE(
    QSize *self,
    const QSize *s,
    Qt::AspectRatioMode mode) {
  self->scale(*s, mode);
}

//  QSize QSize::scaled(int w, int h, Qt::AspectRatioMode mode) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize6scaledEiiN2Qt15AspectRatioModeE(
    const QSize *self,
    int w,
    int h,
    Qt::AspectRatioMode mode) {
  return new QSize(self->scaled(w, h, mode));
}

//  QSize QSize::scaled(const QSize &s, Qt::AspectRatioMode mode) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize6scaledERKS_N2Qt15AspectRatioModeE(
    const QSize *self,
    const QSize *s,
    Qt::AspectRatioMode mode) {
  return new QSize(self->scaled(*s, mode));
}

//  QSize QSize::expandedTo(const QSize &a0) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize10expandedToERKS_(
    const QSize *self,
    const QSize *a0) {
  return new QSize(self->expandedTo(*a0));
}

//  QSize QSize::boundedTo(const QSize &a0) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize9boundedToERKS_(const QSize *self, const QSize *a0) {
  return new QSize(self->boundedTo(*a0));
}

//  QSize QSize::grownBy(QMargins m) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize7grownByE8QMargins(
    const QSize *self,
    const QMargins *m) {
  return new QSize(self->grownBy(*m));
}

//  QSize QSize::shrunkBy(QMargins m) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize8shrunkByE8QMargins(
    const QSize *self,
    const QMargins *m) {
  return new QSize(self->shrunkBy(*m));
}

//  QSize &QSize::operator+=(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizepLERKS_(QSize *self, const QSize *a0) {
  self->operator+=(*a0);
}

//  QSize &QSize::operator-=(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizemIERKS_(QSize *self, const QSize *a0) {
  self->operator-=(*a0);
}

//  QSize &QSize::operator*=(qreal c)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizemLEd(QSize *self, qreal c) {
  self->operator*=(c);
}

//  QSize &QSize::operator/=(qreal c)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizedVEd(QSize *self, qreal c) {
  self->operator/=(c);
}

//  bool operator==(const QSize &lhs, const QSize &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK5QSizeS1_(const QSize *lhs, const QSize *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QSize &lhs, const QSize &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK5QSizeS1_(const QSize *lhs, const QSize *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QSize operator+(const QSize &s1, const QSize &s2)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZplRK5QSizeS1_(const QSize *s1, const QSize *s2) {
  return new QSize(operator+(*s1, *s2));
}

//  QSize operator-(const QSize &s1, const QSize &s2)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZmiRK5QSizeS1_(const QSize *s1, const QSize *s2) {
  return new QSize(operator-(*s1, *s2));
}

//  QSize operator*(const QSize &s, qreal c)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZmlRK5QSized(const QSize *s, qreal c) {
  return new QSize(operator*(*s, c));
}

//  QSize operator*(qreal c, const QSize &s)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZmldRK5QSize(qreal c, const QSize *s) {
  return new QSize(operator*(c, *s));
}

//  QSize operator/(const QSize &s, qreal c)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZdvRK5QSized(const QSize *s, qreal c) {
  return new QSize(operator/(*s, c));
}

//  QSizeF QSize::toSizeF() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK5QSize7toSizeFEv(const QSize *self) {
  return new QSizeF(self->toSizeF());
}

//  QSize::QSize(Representation w, Representation h)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1EN9QtPrivate16QCheckedIntegers11QCheckedIntIiNS1_13SafeCheckImplIiEENS1_18AssertReportPolicyEEES6_(
    const QSize::Representation *w,
    const QSize::Representation *h) {
  return new QSize(*w, *h);
}

//  QSize::~QSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizeD1Ev(QSize *self) {
  delete self;
}

//  QList<QSize>::QList()
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_list_make_QSize() {
  return new QList<QSize>();
}

//  void QList<QSize>::append(const QSize &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSize(QList<QSize> *self, const QSize *element) {
  self->append(*element);
}

//  qsizetype QList<QSize>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSize(const QList<QSize> *self) {
  return self->size();
}

//  const QSize &QList<QSize>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSize *ritual_list_at_QSize(const QList<QSize> *self, long long index) {
  return new QSize(self->at(index));
}

//  QList<QSize>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSize(QList<QSize> *self) {
  delete self;
}

//  int &QSize::rwidth()
extern "C" Q_DECL_EXPORT
int *ritual_ZN5QSize6rwidthEv(
    QSize *self) {
  return &(self->rwidth());
}

//  int &QSize::rheight()
extern "C" Q_DECL_EXPORT
int *ritual_ZN5QSize7rheightEv(
    QSize *self) {
  return &(self->rheight());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSize::QSize(const QSize &other)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1ERKS_(const QSize *other) {
  return new QSize(*other);
}
