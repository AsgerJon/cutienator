//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qstring.h>
#include <QtGui/qglyphrun.h>
#include <QtCore/qlist.h>

//  QTextFragment::QTextFragment(const QTextDocumentPrivate *priv, int f, int
//      fe)
extern "C" Q_DECL_EXPORT
QTextFragment *ritual_ZN13QTextFragmentC1EPK20QTextDocumentPrivateii(
    const QTextDocumentPrivate *priv,
    int f,
    int fe) {
  return new QTextFragment(priv, f, fe);
}

//  QTextFragment::QTextFragment()
extern "C" Q_DECL_EXPORT
QTextFragment *ritual_ZN13QTextFragmentC1Ev() {
  return new QTextFragment();
}

//  QTextFragment::QTextFragment(const QTextFragment &o)
extern "C" Q_DECL_EXPORT
QTextFragment *ritual_ZN13QTextFragmentC1ERKS_(const QTextFragment *o) {
  return new QTextFragment(*o);
}

//  QTextFragment &QTextFragment::operator=(const QTextFragment &o)
extern "C" Q_DECL_EXPORT
QTextFragment *ritual_ZN13QTextFragmentaSERKS_(
    QTextFragment *self,
    const QTextFragment *o) {
  return &(self->operator=(*o));
}

//  bool QTextFragment::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTextFragment7isValidEv(const QTextFragment *self) {
  return self->isValid();
}

//  bool QTextFragment::operator==(const QTextFragment &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTextFragmenteqERKS_(
    const QTextFragment *self,
    const QTextFragment *o) {
  return self->operator==(*o);
}

//  bool QTextFragment::operator!=(const QTextFragment &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTextFragmentneERKS_(
    const QTextFragment *self,
    const QTextFragment *o) {
  return self->operator!=(*o);
}

//  bool QTextFragment::operator<(const QTextFragment &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTextFragmentltERKS_(
    const QTextFragment *self,
    const QTextFragment *o) {
  return self->operator<(*o);
}

//  int QTextFragment::position() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QTextFragment8positionEv(const QTextFragment *self) {
  return self->position();
}

//  int QTextFragment::length() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QTextFragment6lengthEv(const QTextFragment *self) {
  return self->length();
}

//  bool QTextFragment::contains(int position) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTextFragment8containsEi(
    const QTextFragment *self,
    int position) {
  return self->contains(position);
}

//  QTextCharFormat QTextFragment::charFormat() const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK13QTextFragment10charFormatEv(
    const QTextFragment *self) {
  return new QTextCharFormat(self->charFormat());
}

//  int QTextFragment::charFormatIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QTextFragment15charFormatIndexEv(const QTextFragment *self) {
  return self->charFormatIndex();
}

//  QString QTextFragment::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QTextFragment4textEv(const QTextFragment *self) {
  return new QString(self->text());
}

#if !defined(QT_NO_RAWFONT)
//  QList<QGlyphRun> QTextFragment::glyphRuns(int from, int length) const
extern "C" Q_DECL_EXPORT
QList<QGlyphRun> *ritual_ZNK13QTextFragment9glyphRunsEii(
    const QTextFragment *self,
    int from,
    int length) {
  return new QList<QGlyphRun>(self->glyphRuns(from, length));
}
#endif  // !defined(QT_NO_RAWFONT)

//  QTextFragment::~QTextFragment()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextFragmentD1Ev(QTextFragment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QTextDocumentPrivate * QTextFragment::p
extern "C" Q_DECL_EXPORT
const QTextDocumentPrivate *ritual_get_13QTextFragment1p(
    QTextFragment *self) {
  return self->p;
}

//  writes the data member const QTextDocumentPrivate * QTextFragment::p
extern "C" Q_DECL_EXPORT
void ritual_set_13QTextFragment1p(
    QTextFragment *self,
    const QTextDocumentPrivate *value) {
  self->p = value;
}

//  reads the data member int QTextFragment::n
extern "C" Q_DECL_EXPORT
int ritual_get_13QTextFragment1n(QTextFragment *self) {
  return self->n;
}

//  writes the data member int QTextFragment::n
extern "C" Q_DECL_EXPORT
void ritual_set_13QTextFragment1n(QTextFragment *self, int value) {
  self->n = value;
}

//  reads the data member int QTextFragment::ne
extern "C" Q_DECL_EXPORT
int ritual_get_13QTextFragment2ne(QTextFragment *self) {
  return self->ne;
}

//  writes the data member int QTextFragment::ne
extern "C" Q_DECL_EXPORT
void ritual_set_13QTextFragment2ne(QTextFragment *self, int value) {
  self->ne = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextFragment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFragment() {
  return new QMetaType(QMetaType::fromType<QTextFragment>());
}
