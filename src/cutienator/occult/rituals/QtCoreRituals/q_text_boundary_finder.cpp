//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtextboundaryfinder.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qtextboundaryfinder.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QTextBoundaryFinder::QTextBoundaryFinder()
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderC1Ev() {
  return new QTextBoundaryFinder();
}

//  QTextBoundaryFinder::QTextBoundaryFinder(const QTextBoundaryFinder
//      &other)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderC1ERKS_(
    const QTextBoundaryFinder *other) {
  return new QTextBoundaryFinder(*other);
}

//  QTextBoundaryFinder::QTextBoundaryFinder(QTextBoundaryFinder &&other)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderC1EOS_(
    QTextBoundaryFinder *other) {
  return new QTextBoundaryFinder(std::move(*other));
}

//  QTextBoundaryFinder &QTextBoundaryFinder::operator=(const
//      QTextBoundaryFinder &other)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderaSERKS_(
    QTextBoundaryFinder *self,
    const QTextBoundaryFinder *other) {
  return &(self->operator=(*other));
}

//  QTextBoundaryFinder &QTextBoundaryFinder::operator=(QTextBoundaryFinder
//      &&other)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderaSEOS_(
    QTextBoundaryFinder *self,
    QTextBoundaryFinder *other) {
  return &(self->operator=(std::move(*other)));
}

//  QTextBoundaryFinder::~QTextBoundaryFinder()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextBoundaryFinderD1Ev(QTextBoundaryFinder *self) {
  delete self;
}

//  void QTextBoundaryFinder::swap(QTextBoundaryFinder &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextBoundaryFinder4swapERS_(
    QTextBoundaryFinder *self,
    QTextBoundaryFinder *other) {
  self->swap(*other);
}

//  QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, const QString
//      &string)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderC1ENS_12BoundaryTypeERK7QString(
    QTextBoundaryFinder::BoundaryType type,
    const QString *string) {
  return new QTextBoundaryFinder(type, *string);
}

//  QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, const QChar
//      *chars, qsizetype length, unsigned char *buffer, qsizetype
//      bufferSize)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderC1ENS_12BoundaryTypeEPK5QCharxPhx(
    QTextBoundaryFinder::BoundaryType type,
    const QChar *chars,
    qsizetype length,
    unsigned char *buffer,
    qsizetype bufferSize) {
  return new QTextBoundaryFinder(type, chars, length, buffer, bufferSize);
}

//  QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, QStringView
//      str, unsigned char *buffer, qsizetype bufferSize)
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder *ritual_ZN19QTextBoundaryFinderC1ENS_12BoundaryTypeE11QStringViewPhx(
    QTextBoundaryFinder::BoundaryType type,
    const QString *str,
    unsigned char *buffer,
    qsizetype bufferSize) {
  return new QTextBoundaryFinder(
      type,
      QStringView(*str),
      buffer,
      bufferSize);
}

//  bool QTextBoundaryFinder::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QTextBoundaryFinder7isValidEv(
    const QTextBoundaryFinder *self) {
  return self->isValid();
}

//  BoundaryType QTextBoundaryFinder::type() const
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder::BoundaryType ritual_ZNK19QTextBoundaryFinder4typeEv(
    const QTextBoundaryFinder *self) {
  return self->type();
}

//  QString QTextBoundaryFinder::string() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QTextBoundaryFinder6stringEv(
    const QTextBoundaryFinder *self) {
  return new QString(self->string());
}

//  void QTextBoundaryFinder::toStart()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextBoundaryFinder7toStartEv(QTextBoundaryFinder *self) {
  self->toStart();
}

//  void QTextBoundaryFinder::toEnd()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextBoundaryFinder5toEndEv(QTextBoundaryFinder *self) {
  self->toEnd();
}

//  qsizetype QTextBoundaryFinder::position() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK19QTextBoundaryFinder8positionEv(
    const QTextBoundaryFinder *self) {
  return self->position();
}

//  void QTextBoundaryFinder::setPosition(qsizetype position)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextBoundaryFinder11setPositionEx(
    QTextBoundaryFinder *self,
    qsizetype position) {
  self->setPosition(position);
}

//  qsizetype QTextBoundaryFinder::toNextBoundary()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QTextBoundaryFinder14toNextBoundaryEv(
    QTextBoundaryFinder *self) {
  return self->toNextBoundary();
}

//  qsizetype QTextBoundaryFinder::toPreviousBoundary()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QTextBoundaryFinder18toPreviousBoundaryEv(
    QTextBoundaryFinder *self) {
  return self->toPreviousBoundary();
}

//  bool QTextBoundaryFinder::isAtBoundary() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QTextBoundaryFinder12isAtBoundaryEv(
    const QTextBoundaryFinder *self) {
  return self->isAtBoundary();
}

//  BoundaryReasons QTextBoundaryFinder::boundaryReasons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QTextBoundaryFinder15boundaryReasonsEv(
    const QTextBoundaryFinder *self) {
  return static_cast<int>(self->boundaryReasons().toInt());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member BoundaryType QTextBoundaryFinder::t
extern "C" Q_DECL_EXPORT
QTextBoundaryFinder::BoundaryType ritual_get_19QTextBoundaryFinder1t(
    QTextBoundaryFinder *self) {
  return self->t;
}

//  writes the data member BoundaryType QTextBoundaryFinder::t
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextBoundaryFinder1t(
    QTextBoundaryFinder *self,
    QTextBoundaryFinder::BoundaryType value) {
  self->t = value;
}

//  reads the data member QString QTextBoundaryFinder::s
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QTextBoundaryFinder1s(QTextBoundaryFinder *self) {
  return new QString(self->s);
}

//  writes the data member QString QTextBoundaryFinder::s
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextBoundaryFinder1s(
    QTextBoundaryFinder *self,
    const QString *value) {
  self->s = *value;
}

//  reads the data member QStringView QTextBoundaryFinder::sv
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QTextBoundaryFinder2sv(QTextBoundaryFinder *self) {
  return new QString(self->sv.toString());
}

//  writes the data member QStringView QTextBoundaryFinder::sv
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextBoundaryFinder2sv(
    QTextBoundaryFinder *self,
    const QString *value) {
  self->sv = QStringView(*value);
}

//  reads the data member qsizetype QTextBoundaryFinder::pos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QTextBoundaryFinder3pos(QTextBoundaryFinder *self) {
  return self->pos;
}

//  writes the data member qsizetype QTextBoundaryFinder::pos
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextBoundaryFinder3pos(
    QTextBoundaryFinder *self,
    qsizetype value) {
  self->pos = value;
}

//  reads the data member uint QTextBoundaryFinder::freeBuffer
extern "C" Q_DECL_EXPORT
uint ritual_get_19QTextBoundaryFinder10freeBuffer(
    QTextBoundaryFinder *self) {
  return self->freeBuffer;
}

//  writes the data member uint QTextBoundaryFinder::freeBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextBoundaryFinder10freeBuffer(
    QTextBoundaryFinder *self,
    uint value) {
  self->freeBuffer = value;
}

//  reads the data member QCharAttributes * QTextBoundaryFinder::attributes
extern "C" Q_DECL_EXPORT
QCharAttributes *ritual_get_19QTextBoundaryFinder10attributes(
    QTextBoundaryFinder *self) {
  return self->attributes;
}

//  writes the data member QCharAttributes * QTextBoundaryFinder::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_19QTextBoundaryFinder10attributes(
    QTextBoundaryFinder *self,
    QCharAttributes *value) {
  self->attributes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextBoundaryFinder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBoundaryFinder() {
  return new QMetaType(QMetaType::fromType<QTextBoundaryFinder>());
}
