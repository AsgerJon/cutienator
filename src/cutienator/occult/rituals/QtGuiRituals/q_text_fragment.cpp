//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qstring.h>
#include <QtGui/qglyphrun.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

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

//  the QMetaType of QTextFragment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFragment() {
  return new QMetaType(QMetaType::fromType<QTextFragment>());
}

#include <QtGui/qtextdocument.h>

//  Whether a block still has both places a fragment lies between, the one
//  before the other. Qt's '--' goes from piece to piece, also where two have
//  one format, which its '++' steps over. Written by hand on 2026-12-17.
static bool cuteLiesIn(
    const QTextBlock &block,
    const QTextBlock::iterator &begins,
    const QTextBlock::iterator &next) {
  QTextBlock::iterator one = block.end();
  const QTextBlock::iterator first = block.begin();
  bool seen = one == next;
  while (one != first) {
    --one;
    if (one == begins)
      return seen;
    if (one == next)
      seen = true;
  }
  return false;
}

//  Where in a document the block is that has a fragment: its number, or -1
//  where Qt has removed the piece the fragment begins with, or the one it
//  ends before. 'ends' is what 'ritual_cute_text_iterator_ends_to' wrote.
//  The block is looked for at 'number', where it was last, and from there
//  outwards; the fragment itself is not read.
//  Written by hand on 2026-12-17.
extern "C" Q_DECL_EXPORT
int ritual_cute_text_fragment_find(
    const QTextDocument *document,
    const QTextBlock::iterator *ends,
    int number) {
  QTextBlock below = document->findBlockByNumber(number);
  QTextBlock above = below.isValid() ? below.previous()
                                     : document->lastBlock();
  while (below.isValid() || above.isValid()) {
    for (const QTextBlock *one : {&below, &above}) {
      if (one->isValid() && cuteLiesIn(*one, ends[0], ends[1]))
        return one->blockNumber();
    }
    if (below.isValid())
      below = below.next();
    if (above.isValid())
      above = above.previous();
  }
  return -1;
}
