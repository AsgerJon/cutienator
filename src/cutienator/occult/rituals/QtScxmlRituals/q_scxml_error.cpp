//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlerror.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlerror.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QScxmlError::QScxmlError()
extern "C" Q_DECL_EXPORT
QScxmlError *ritual_ZN11QScxmlErrorC1Ev() {
  return new QScxmlError();
}

//  QScxmlError::QScxmlError(const QString &fileName, int line, int column,
//      const QString &description)
extern "C" Q_DECL_EXPORT
QScxmlError *ritual_ZN11QScxmlErrorC1ERK7QStringiiS2_(
    const QString *fileName,
    int line,
    int column,
    const QString *description) {
  return new QScxmlError(*fileName, line, column, *description);
}

//  QScxmlError::QScxmlError(const QScxmlError &a0)
extern "C" Q_DECL_EXPORT
QScxmlError *ritual_ZN11QScxmlErrorC1ERKS_(const QScxmlError *a0) {
  return new QScxmlError(*a0);
}

//  QScxmlError &QScxmlError::operator=(const QScxmlError &a0)
extern "C" Q_DECL_EXPORT
QScxmlError *ritual_ZN11QScxmlErroraSERKS_(
    QScxmlError *self,
    const QScxmlError *a0) {
  return &(self->operator=(*a0));
}

//  QScxmlError::~QScxmlError()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QScxmlErrorD1Ev(QScxmlError *self) {
  delete self;
}

//  bool QScxmlError::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QScxmlError7isValidEv(const QScxmlError *self) {
  return self->isValid();
}

//  QString QScxmlError::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QScxmlError8fileNameEv(const QScxmlError *self) {
  return new QString(self->fileName());
}

//  int QScxmlError::line() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QScxmlError4lineEv(const QScxmlError *self) {
  return self->line();
}

//  int QScxmlError::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QScxmlError6columnEv(const QScxmlError *self) {
  return self->column();
}

//  QString QScxmlError::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QScxmlError11descriptionEv(const QScxmlError *self) {
  return new QString(self->description());
}

//  QString QScxmlError::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QScxmlError8toStringEv(const QScxmlError *self) {
  return new QString(self->toString());
}

//  QList<QScxmlError>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlError> *ritual_list_make_QScxmlError() {
  return new QList<QScxmlError>();
}

//  void QList<QScxmlError>::append(const QScxmlError &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlError(
    QList<QScxmlError> *self,
    const QScxmlError *element) {
  self->append(*element);
}

//  qsizetype QList<QScxmlError>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlError(const QList<QScxmlError> *self) {
  return self->size();
}

//  const QScxmlError &QList<QScxmlError>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScxmlError *ritual_list_at_QScxmlError(
    const QList<QScxmlError> *self,
    long long index) {
  return new QScxmlError(self->at(index));
}

//  QList<QScxmlError>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlError(QList<QScxmlError> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlError, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlError() {
  return new QMetaType(QMetaType::fromType<QScxmlError>());
}

//  the meta-object moc wrote for QScxmlError, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlError() {
  return &QScxmlError::staticMetaObject;
}

//  the QMetaType of QList<QScxmlError>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScxmlError() {
  return new QMetaType(QMetaType::fromType<QList<QScxmlError>>());
}

//  the QMetaSequence of QList<QScxmlError>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScxmlError() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScxmlError>>());
}
