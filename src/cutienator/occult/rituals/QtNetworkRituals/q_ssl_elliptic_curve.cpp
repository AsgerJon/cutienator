//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qsslellipticcurve.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/qsslellipticcurve.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QSslEllipticCurve::QSslEllipticCurve()
extern "C" Q_DECL_EXPORT
QSslEllipticCurve *ritual_ZN17QSslEllipticCurveC1Ev() {
  return new QSslEllipticCurve();
}

//  QSslEllipticCurve QSslEllipticCurve::fromShortName(const QString &name)
extern "C" Q_DECL_EXPORT
QSslEllipticCurve *ritual_ZN17QSslEllipticCurve13fromShortNameERK7QString(
    const QString *name) {
  return new QSslEllipticCurve(QSslEllipticCurve::fromShortName(*name));
}

//  QSslEllipticCurve QSslEllipticCurve::fromLongName(const QString &name)
extern "C" Q_DECL_EXPORT
QSslEllipticCurve *ritual_ZN17QSslEllipticCurve12fromLongNameERK7QString(
    const QString *name) {
  return new QSslEllipticCurve(QSslEllipticCurve::fromLongName(*name));
}

//  QString QSslEllipticCurve::shortName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSslEllipticCurve9shortNameEv(
    const QSslEllipticCurve *self) {
  return new QString(self->shortName());
}

//  QString QSslEllipticCurve::longName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QSslEllipticCurve8longNameEv(
    const QSslEllipticCurve *self) {
  return new QString(self->longName());
}

//  bool QSslEllipticCurve::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QSslEllipticCurve7isValidEv(const QSslEllipticCurve *self) {
  return self->isValid();
}

//  bool QSslEllipticCurve::isTlsNamedCurve() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QSslEllipticCurve15isTlsNamedCurveEv(
    const QSslEllipticCurve *self) {
  return self->isTlsNamedCurve();
}

//  bool operator==(QSslEllipticCurve lhs, QSslEllipticCurve rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq17QSslEllipticCurveS_(
    const QSslEllipticCurve *lhs,
    const QSslEllipticCurve *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(QSslEllipticCurve lhs, QSslEllipticCurve rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zne17QSslEllipticCurveS_(
    const QSslEllipticCurve *lhs,
    const QSslEllipticCurve *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QSslEllipticCurve::~QSslEllipticCurve()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSslEllipticCurveD1Ev(QSslEllipticCurve *self) {
  delete self;
}

//  QList<QSslEllipticCurve>::QList()
extern "C" Q_DECL_EXPORT
QList<QSslEllipticCurve> *ritual_list_make_QSslEllipticCurve() {
  return new QList<QSslEllipticCurve>();
}

//  void QList<QSslEllipticCurve>::append(const QSslEllipticCurve &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSslEllipticCurve(
    QList<QSslEllipticCurve> *self,
    const QSslEllipticCurve *element) {
  self->append(*element);
}

//  qsizetype QList<QSslEllipticCurve>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSslEllipticCurve(
    const QList<QSslEllipticCurve> *self) {
  return self->size();
}

//  const QSslEllipticCurve &QList<QSslEllipticCurve>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSslEllipticCurve *ritual_list_at_QSslEllipticCurve(
    const QList<QSslEllipticCurve> *self,
    long long index) {
  return new QSslEllipticCurve(self->at(index));
}

//  QList<QSslEllipticCurve>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSslEllipticCurve(QList<QSslEllipticCurve> *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)

//  QSslEllipticCurve::QSslEllipticCurve(const QSslEllipticCurve &other)
extern "C" Q_DECL_EXPORT
QSslEllipticCurve *ritual_ZN17QSslEllipticCurveC1ERKS_(
    const QSslEllipticCurve *other) {
  return new QSslEllipticCurve(*other);
}

//  reads the data member int QSslEllipticCurve::id
extern "C" Q_DECL_EXPORT
int ritual_get_17QSslEllipticCurve2id(QSslEllipticCurve *self) {
  return self->id;
}

//  writes the data member int QSslEllipticCurve::id
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslEllipticCurve2id(QSslEllipticCurve *self, int value) {
  self->id = value;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)

//  the QMetaType of QSslEllipticCurve, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslEllipticCurve() {
  return new QMetaType(QMetaType::fromType<QSslEllipticCurve>());
}

//  the QMetaType of QList<QSslEllipticCurve>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSslEllipticCurve() {
  return new QMetaType(QMetaType::fromType<QList<QSslEllipticCurve>>());
}

//  the QMetaSequence of QList<QSslEllipticCurve>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSslEllipticCurve() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSslEllipticCurve>>());
}

#endif  // QT_CONFIG(ssl)
